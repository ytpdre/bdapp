# 舞e家（wuejia）2.1.4 — uni-app 可构建源码还原

由官方 Android 安装包 **wuejia 2.1.4** 反编译产物还原出的 uni-app（Vue 2 + CLI 2.x）工程，可直接 `npm install && npm run build:h5` / `npm run build:app-plus` 构建，也可用 HBuilderX 打开后运行到手机。

## 1. 还原对象与来源

| 项 | 说明 |
| --- | --- |
| 原始包 | Android APK `wuejia@2.1.4` |
| 视图层来源 | `assets/apps/__UNI__*/www/app-view.js`（页面 render / staticRenderFns / 样式模块） |
| 逻辑层来源 | `assets/apps/__UNI__*/www/app-service.js`（webpack 打包的业务模块） |
| 框架 | uni-app CLI 2.0.2（Vue 2.6.14 + Vuex 3） |
| UI 库 | uView UI 2.0.38（`uni_modules/uview-ui`，取自 npmmirror 官方包） |

## 2. 还原策略

还原分为三层，**业务逻辑保持原样，只重建壳与视图**：

1. **逻辑层（`internal/`）**
   `app-service.js` 的 webpack bundle 按模块 ID 拆分为 `internal/modules/*.js`（共 507 个），由 `internal/runtime.js` 提供与原 bundle 一致的 `require(id)` 解析（含循环依赖缓存与 `__esModule` 互操作）。业务代码未做人工改写。
2. **视图层（`pages/` `components/`）**
   用自研反编译器把 `app-view.js` 中的 `render` 函数反编译为 Vue 模板：`_c('view') → <view>`、`_v/_s → {{ }}`、`v-if/v-else/v-for/v-show/v-model/事件绑定` 还原，`!0/!1 → true/false`、`\uXXXX → 中文原文`；样式从对应 CSS 模块中提取并清理为 scoped SCSS。
3. **壳层（工程根）**
   `manifest.json`、`pages.json`、`main.js`、`App.vue`、`uni.scss`、`store/`、`babel.config.js`、`vue.config.js`、`postcss.config.js` 按 uni-app 规范重建，页面路由与原包一致（含自定义 tabBar `components/DefineTarbar.vue`）。

## 3. 构建

```bash
# 建议使用国内镜像安装（依赖树为 uni-app 2.x，需放宽 peer 校验）
npm config set registry https://registry.npmmirror.com
npm install --legacy-peer-deps

npm run build:h5          # H5 产物 → dist/build/h5
npm run build:app-plus    # App 资源 → dist/build/app-plus（HBuilderX 导入制作 wgt/apk）
npm run dev:h5            # 本地开发调试
```

说明：
- 各 script 已内置 `UNI_INPUT_DIR=./`。仓库内保留空的 `src/` 目录时，uni-app CLI 会误判输入目录，该变量用于固定为工程根。
- Node 18/20/22 均可构建；Node 17+ 若遇 OpenSSL 报错，加 `NODE_OPTIONS=--openssl-legacy-provider`。
- CLI 2.x 的 `@dcloudio/*` 依赖版本需保持一致（本工程使用 `2.0.2-5030920261208001`）。

## 4. 构建验证结果（本仓库实测）

| 目标 | 命令 | 结果 |
| --- | --- | --- |
| H5 | `npm run build:h5` | ✅ Build complete（产物 9.6 MB，240 文件） |
| App（app-plus） | `npm run build:app-plus` | ✅ Build complete（产物 9.8 MB） |
| 微信小程序 | `npm run build:mp-weixin` | ⚠️ 未通过：uView 的 SCSS 在小程序端编译报 `definePropertyModule.f is not a function`，需按 mp 端要求裁剪 uView 样式后另行适配 |

## 5. 目录结构

```
├── App.vue                 # 全局样式与生命周期
├── main.js                 # Vue 实例、uView、Vuex 挂载
├── manifest.json           # 应用配置（appid/权限/平台参数）
├── pages.json              # 路由表与 tabBar（与原包一致）
├── uni.scss                # 全局 SCSS 变量（含 uView 主题变量引入）
├── components/             # VersionPopup / instColumn / DefineTarbar / jj-expandable-text
├── pages/                  # 17 个页面（首页、知识中心、舞圈、我的、机构、课程、协议等）
├── internal/               # 反编译运行时：runtime.js + 507 个原始业务模块
├── store/                  # Vuex 最小壳
├── static/                 # 原包静态资源（216 个，图片/字体/HTML）
└── uni_modules/uview-ui/   # uView 2.0.38
```

## 6. 已知限制

- 视图层为 **语义等价还原**：模板由 render 函数反编译得到，结构与数据绑定还原，但不保证与原始 `.vue` 源码逐字一致（原包不含源码）。
- `pages/agreement/index.vue` 为骨架页：原 bundle 中未找到一一对应的独立页面模块，按线上路由与通用 rich-text 形态重建。
- `store/index.js` 为最小 Vuex 壳：原 vuex 定义被内联进业务模块，未单独提取为独立 store 模块。
- 组件自动注册、条件编译分支（`#ifdef`）、部分动态 `component` 与自定义指令按原 bundle 行为保留在运行时中，未逐项反编译为独立文件。
- 接口域名、鉴权 token、签名逻辑均沿用原包运行时逻辑，未做任何替换或硬编码注入。

## 7. 自动构建与发布（GitHub Actions）

仓库内置 workflow：`.github/workflows/build-release.yml`，无需本地环境即可构建并发布。

触发方式：
- 推送 `v*` 形式的 tag（如 `git tag v2.1.4 && git push origin v2.1.4`）；
- 或在 Actions 页面手动 `Run workflow`，可填 `release_tag`（留空则用 `build-<run_number>`）。

流程：`npm install --legacy-peer-deps` → `npm run build:h5` → `npm run build:app-plus` → 打包 zip → 上传 artifact → 用 `softprops/action-gh-release` 发布到 Releases。

产物：
| 文件 | 说明 |
| --- | --- |
| `bdapp-2.1.4-h5.zip` | H5 站点产物，解压后可直接静态部署 |
| `bdapp-2.1.4-app-plus.zip` | App 资源，用 HBuilderX 导入后可离线打包为 wgt/apk |

## 8. 免责声明

本仓库仅用于**已授权范围内的技术研究与遗留系统维护**（源码丢失后的可维护性重建）。应用名称、界面、素材与业务逻辑的权利归原权利人所有，请勿用于商业分发或二次发布。