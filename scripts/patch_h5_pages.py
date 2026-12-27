#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 uni-app H5 构建产物加工为可部署到 GitHub Pages 子路径（默认 /bdapp/）的静态站点。

做三件事：
1. 业务代码里写死的 "/static/xxx" 绝对路径补上子路径前缀，避免部署到子路径后 404；
2. 修正 index.html 的 title；
3. 写入 .nojekyll，避免 Pages 以 Jekyll 处理下划线目录。

用法: python3 scripts/patch_h5_pages.py [--dir dist/build/h5] [--base /bdapp/]
"""
import argparse
import os
import sys

TEXT_EXT = {'.js', '.css', '.html'}


def iter_text_files(root):
    for cur, _dirs, files in os.walk(root):
        for name in files:
            if os.path.splitext(name)[1].lower() in TEXT_EXT:
                yield os.path.join(cur, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='dist/build/h5')
    ap.add_argument('--base', default='/bdapp/')
    args = ap.parse_args()

    root = args.dir
    if not os.path.isdir(root):
        sys.exit('目录不存在: %s' % root)

    base = '/' + args.base.strip('/') + '/'
    if base == '//':
        base = '/'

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

    index = os.path.join(root, 'index.html')
    if os.path.isfile(index):
        with open(index, 'r', encoding='utf-8') as f:
            html = f.read()
        if '<title>Vue App</title>' in html:
            html = html.replace('<title>Vue App</title>', '<title>舞e家</title>')
            with open(index, 'w', encoding='utf-8') as f:
                f.write(html)

    with open(os.path.join(root, '.nojekyll'), 'w', encoding='utf-8') as f:
        f.write('')

    print('[patch_h5_pages] base=%s 改写文件=%d 命中引用=%d' % (base, changed_files, total_hits))
    print('[patch_h5_pages] 提示: 站点入口 https://<user>.github.io%s' % base)


if __name__ == '__main__':
    main()