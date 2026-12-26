#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 uni-app 的 app-plus 构建产物注入 DCloud 离线打包基座工程，并改写工程配置。

用法:
  python3 scripts/prepare_apk_base.py \
      --base-dir base --www dist/build/app-plus --appid __UNI__A1F036D \
      --app-name 舞e家 --version-name 2.1.4 --version-code 90
"""
import argparse
import re
import shutil
from pathlib import Path


def replace_first(pattern: str, repl: str, text: str) -> str:
    return re.sub(pattern, repl, text, count=1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--base-dir', required=True, help='离线打包基座工程根目录')
    ap.add_argument('--www', required=True, help='app-plus 构建产物目录 (dist/build/app-plus)')
    ap.add_argument('--appid', required=True, help='uni-app appid，例如 __UNI__A1F036D')
    ap.add_argument('--app-name', default='', help='应用显示名')
    ap.add_argument('--version-name', default='', help='versionName')
    ap.add_argument('--version-code', default='', help='versionCode')
    ap.add_argument('--application-id', default='', help='Android applicationId，留空则沿用基座值')
    ap.add_argument('--appkey', default='', help='DCloud appkey，留空则沿用基座内置值')
    ap.add_argument('--abi', default='', help='abiFilters，留空则沿用基座配置')
    args = ap.parse_args()

    base = Path(args.base_dir).resolve()
    www_src = Path(args.www).resolve()
    module = base / 'simpleDemo'
    if not module.is_dir():
        raise SystemExit(f'基座工程结构异常，缺少 simpleDemo: {base}')
    if not (www_src / 'manifest.json').is_file():
        raise SystemExit(f'app-plus 产物缺少 manifest.json: {www_src}')

    # 1. 替换 assets/apps 下的应用资源
    apps_dir = module / 'src/main/assets/apps'
    shutil.rmtree(apps_dir, ignore_errors=True)
    apps_dir.mkdir(parents=True, exist_ok=True)
    www_dst = apps_dir / args.appid / 'www'
    shutil.copytree(www_src, www_dst)
    www_files = sum(1 for p in www_dst.rglob('*') if p.is_file())
    print(f'[inject] apps/{args.appid}/www 文件数: {www_files}')

    # 2. dcloud_control.xml
    control = module / 'src/main/assets/data/dcloud_control.xml'
    control.write_text(
        '<hbuilder>\n<apps>\n    <app appid="%s" appver=""/>\n</apps>\n</hbuilder>\n' % args.appid,
        encoding='utf-8',
    )
    print(f'[patch] dcloud_control.xml -> appid={args.appid}')

    # 3. build.gradle: applicationId / versionCode / versionName / abiFilters
    gradle = module / 'build.gradle'
    g = gradle.read_text(encoding='utf-8')
    if args.application_id:
        g = replace_first(r'applicationId\s+"[^"]*"', 'applicationId "%s"' % args.application_id, g)
        print(f'[patch] applicationId -> {args.application_id}')
    if args.version_code:
        g = replace_first(r'versionCode\s+\d+', 'versionCode %s' % args.version_code, g)
        print(f'[patch] versionCode -> {args.version_code}')
    if args.version_name:
        g = replace_first(r'versionName\s+"[^"]*"', 'versionName "%s"' % args.version_name, g)
        print(f'[patch] versionName -> {args.version_name}')
    if args.abi:
        g = replace_first(r"abiFilters\s+'[^']*'", "abiFilters '%s'" % args.abi, g)
        print(f'[patch] abiFilters -> {args.abi}')
    gradle.write_text(g, encoding='utf-8')

    # 4. AndroidManifest: dcloud_appkey
    manifest = module / 'src/main/AndroidManifest.xml'
    m = manifest.read_text(encoding='utf-8')
    if args.appkey:
        m2 = re.sub(
            r'(android:name="dcloud_appkey"\s+android:value=")[^"]*(")',
            lambda mo: mo.group(1) + args.appkey + mo.group(2),
            m,
            count=1,
        )
        if m2 == m:
            raise SystemExit('未能定位 dcloud_appkey meta-data，请检查基座 AndroidManifest.xml')
        manifest.write_text(m2, encoding='utf-8')
        print(f'[patch] dcloud_appkey -> {args.appkey}')
    else:
        cur = re.search(r'android:name="dcloud_appkey"\s+android:value="([^"]*)"', m)
        print(f'[keep ] dcloud_appkey -> {cur.group(1) if cur else "(未找到)"}')

    # 5. strings.xml: 应用名
    strings = module / 'src/main/res/values/strings.xml'
    if args.app_name and strings.is_file():
        s = strings.read_text(encoding='utf-8')
        s2 = re.sub(
            r'(<string name="app_name">)[^<]*(</string>)',
            lambda mo: mo.group(1) + args.app_name + mo.group(2),
            s,
            count=1,
        )
        strings.write_text(s2, encoding='utf-8')
        print(f'[patch] app_name -> {args.app_name}')

    # 6. 移除基座随附的本机 SDK 路径，交由 Android SDK 环境变量接管
    local_props = base / 'local.properties'
    if local_props.exists():
        local_props.unlink()
        print('[clean] 已删除基座 local.properties')

    print('[done] 基座工程已就绪')


if __name__ == '__main__':
    main()