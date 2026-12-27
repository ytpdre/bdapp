#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 uni-app H5 构建产物加工为可部署到 GitHub Pages 子路径（默认 /bdapp/）的静态站点。

做的事：
1. 业务代码里写死的 "/static/xxx" 绝对路径补上子路径前缀，避免部署到子路径后 404；
2. 修正 index.html 的 title；
3. 写入 .nojekyll，避免 Pages 以 Jekyll 处理下划线目录；
4. 首屏加速：为入口 <script> 注入 preload（避免两个大 JS 串行排队下载）、
   注入内联首屏骨架（减少白屏观感与布局抖动）、注册 Service Worker；
5. 生成 sw.js：首屏资源预缓存 + 静态资源 stale-while-revalidate + 导航请求网络优先带离线回退。

用法: python3 scripts/patch_h5_pages.py [--dir dist/build/h5] [--base /bdapp/] [--no-sw]
"""
import argparse
import hashlib
import json
import os
import re
import sys

TEXT_EXT = {'.js', '.css', '.html'}

SKELETON = (
    '<div id="app">'
    '<div style="display:flex;align-items:center;justify-content:center;'
    'height:100vh;font:14px/1.6 -apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Microsoft YaHei\',sans-serif;'
    'color:#8a8f99;background:#fff;">加载中…</div>'
    '</div>'
)

SKELETON_CSS = (
    '<style>html,body{margin:0;padding:0;background:#fff;'
    '-webkit-tap-highlight-color:transparent}#app{min-height:100vh}</style>'
)

SW_REG = """<script>
(function () {
  if (!('serviceWorker' in navigator)) return;
  if (location.protocol !== 'https:') return;
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('%(sw)s', { scope: '%(scope)s' }).catch(function () {});
  });
})();
</script>
"""

SW_JS = """/* 由 patch_h5_pages.py 生成：首屏资源预缓存 + 静态资源 stale-while-revalidate */
var VER = '%(ver)s';
var SCOPE = '%(scope)s';
var CORE = %(core)s;
var CORE_SET = {};
CORE.forEach(function (u) { CORE_SET[u] = 1; });

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(VER).then(function (c) {
      return Promise.all(CORE.map(function (u) {
        return c.add(new Request(u, { cache: 'reload' })).catch(function () {});
      }));
    }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys().then(function (ks) {
      return Promise.all(ks.filter(function (k) { return k !== VER; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  var path = url.pathname;

  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req).then(function (res) {
        if (res && res.ok) {
          var copy = res.clone();
          caches.open(VER).then(function (c) { c.put(req, copy); });
        }
        return res;
      }).catch(function () {
        return caches.match(req).then(function (m) {
          return m || caches.match(SCOPE + 'index.html') || caches.match(SCOPE);
        });
      })
    );
    return;
  }

  if (!CORE_SET[path] && path.indexOf('/static/') === -1) return;

  e.respondWith(
    caches.match(req).then(function (hit) {
      var net = fetch(req).then(function (res) {
        if (res && res.ok) {
          var copy = res.clone();
          caches.open(VER).then(function (c) { c.put(req, copy); });
        }
        return res;
      }).catch(function () { return hit; });
      return hit || net;
    })
  );
});
"""


def iter_text_files(root):
    for cur, _dirs, files in os.walk(root):
        for name in files:
            if os.path.splitext(name)[1].lower() in TEXT_EXT:
                yield os.path.join(cur, name)


def fix_base_paths(root, base):
    patterns = [
        ('"/static/', '"%sstatic/' % base),
        ("'/static/", "'%sstatic/" % base),
        ('url(/static/', 'url(%sstatic/' % base),
        ('url("/static/', 'url("%sstatic/' % base),
        ("url('/static/", "url('%sstatic/" % base),
        ('(/static/', '(%sstatic/' % base),
    ]
    changed_files = 0
    total_hits = 0
    for path in iter_text_files(root):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                text = f.read()
        except UnicodeDecodeError:
            continue
        origin = text
        hits = 0
        for old, new in patterns:
            hits += text.count(old)
            text = text.replace(old, new)
        if text != origin:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
            changed_files += 1
            total_hits += hits
    return changed_files, total_hits


def collect_assets(html, root, base):
    """返回 index.html 引用到的同源脚本/样式绝对路径（用于 preload 与 SW 预缓存）。"""
    out = []
    for m in re.finditer(r'<script[^>]+src="([^"]+)"', html):
        out.append(m.group(1))
    for m in re.finditer(r'<link[^>]+href="([^"]+\.css[^"]*)"', html):
        out.append(m.group(1))
    seen, uniq = set(), []
    for u in out:
        if u.startswith('http') or u in seen:
            continue
        seen.add(u)
        uniq.append(u)
    return uniq


def enhance_index(root, base, with_sw):
    index = os.path.join(root, 'index.html')
    if not os.path.isfile(index):
        return 0

    with open(index, 'r', encoding='utf-8') as f:
        html = f.read()

    if '<title>Vue App</title>' in html:
        html = html.replace('<title>Vue App</title>', '<title>舞e家</title>')

    assets = collect_assets(html, root, base)

    preload = ''.join(
        '<link rel="preload" as="%s" href="%s"%s>\n' % (
            'style' if a.split('?')[0].endswith('.css') else 'script',
            a,
            '' if a.split('?')[0].endswith('.css') else ' crossorigin',
        )
        for a in assets
    )

    head_inject = SKELETON_CSS + preload + (
        '<meta name="theme-color" content="#ffffff">\n'
    )
    if '</head>' in html and 'rel="preload"' not in html:
        html = html.replace('</head>', head_inject + '</head>', 1)

    if '<div id="app"></div>' in html:
        html = html.replace('<div id="app"></div>', SKELETON, 1)

    if with_sw:
        reg = SW_REG % {'sw': base + 'sw.js', 'scope': base}
        if '</body>' in html and 'serviceWorker' not in html:
            html = html.replace('</body>', reg + '</body>', 1)

    with open(index, 'w', encoding='utf-8') as f:
        f.write(html)

    if with_sw:
        core = [base] + [base + 'index.html'.lstrip('/')] + assets
        ver = hashlib.sha1(''.join(assets).encode('utf-8')).hexdigest()[:12]
        sw = SW_JS % {
            'ver': 'bdapp-' + ver,
            'scope': base,
            'core': json.dumps(core, ensure_ascii=False),
        }
        with open(os.path.join(root, 'sw.js'), 'w', encoding='utf-8') as f:
            f.write(sw)

    return len(assets)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='dist/build/h5')
    ap.add_argument('--base', default='/bdapp/')
    ap.add_argument('--no-sw', action='store_true', help='不生成 Service Worker')
    args = ap.parse_args()

    root = args.dir
    if not os.path.isdir(root):
        sys.exit('目录不存在: %s' % root)

    base = '/' + args.base.strip('/') + '/'
    if base == '//':
        base = '/'

    changed_files, total_hits = fix_base_paths(root, base)
    n_assets = enhance_index(root, base, not args.no_sw)

    with open(os.path.join(root, '.nojekyll'), 'w', encoding='utf-8') as f:
        f.write('')

    print('[patch_h5_pages] base=%s 改写文件=%d 命中引用=%d' % (base, changed_files, total_hits))
    print('[patch_h5_pages] 首屏预加载资源=%d sw=%s' % (n_assets, 'off' if args.no_sw else 'on'))
    print('[patch_h5_pages] 提示: 站点入口 https://<user>.github.io%s' % base)


if __name__ == '__main__':
    main()
