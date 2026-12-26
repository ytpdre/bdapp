# 还原方法与校验记录

## 1. 工具链

| 脚本 | 作用 |
| --- | --- |
| `decompile.js` | render 函数 → Vue 模板：标签映射、插值、指令还原、布尔字面量与 unicode 解码、嵌套 `v-for` 作用域重命名 |
| `build_pages.js` | 按页面/组件清单批量组装 SFC：模板 + 逻辑模块 + CSS（含从字符串池中提取规则、剔除混入的 JS 片段、去除编译期 `data-v-*` 标记、H5 产物标签回写为 uni 标签） |
| `check_vue.js` | 用 `vue-template-compiler` 编译每个 `<template>`，用 `node --check` 校验每个 `<script>` |

## 2. 视图层还原要点

- `_c('view',{staticClass:"a"})` → `<view class="a">`；`_v(_s(x))` → `{{ x }}`
- `!0 / !1` 还原为 `true / false`；`\uXXXX` 还原为中文
- 嵌套 `v-for` 的别名重命名冲突：反编译时按作用域栈重新编号，避免外层变量被子层误标
- 样式：原包样式为 CSS 模块（单个长字符串），按 class 命中关系映射到页面；拼接时剔除误并入的 JS 片段，保证 SCSS 可编译

## 3. 逻辑层还原要点

- 每个 webpack 模块输出为 `internal/modules/<id>.js`，形态为 `function (module, exports, n) { ... }`
- `internal/runtime.js` 维护模块注册表与缓存，导出 `require(id)`，与 bundle 内 `n("xxxx")` 语义一致
- 页面脚本以「原始模块执行 + 对象字面量导出」方式接入：执行模块后取 `exports.default`，删除原 `render/staticRenderFns`（模板已还原），并以 `{ ...options, name }` 形式导出，便于各端编译器静态识别组件名

## 4. 壳层重建

- `pages.json` 路由与原包页面一一对应，含 4 个 tab 的自定义 tabBar
- `main.js` 引入 uView 2.0.38 与 Vuex；`uni.scss` 顶部引入 uView 主题变量（否则页面中的 `$u-*` 变量会报 `Undefined variable`）
- `postcss.config.js` 使用 `postcss-comment` 解析器，兼容样式内 `//` 注释

## 5. 依赖补齐过程（构建排障记录）

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `Cannot find module '@dcloudio/uni-cli-shared/lib/util'` | CLI 2.x 构建器依赖未随主包安装 | 安装同版本 `@dcloudio/uni-cli-shared` |
| `Cannot find module '@dcloudio/webpack-uni-pages-loader/package.json'` | 页面/组件 loader 缺失 | 补齐 `webpack-uni-pages-loader`、`webpack-uni-mp-loader`、`uni-migration` |
| `Cannot find module '@dcloudio/uni-i18n'` | 国际化运行时缺失 | 安装同版本 `uni-i18n` |
| `src/manifest.json does not exist` | 工程根存在空 `src/` 目录，CLI 误判输入目录 | 构建脚本固定 `UNI_INPUT_DIR=./` |
| `SassError: Undefined variable: $u-primary-light` | 页面样式使用 uView 变量但未全局引入 | `uni.scss` 顶部 `@import '@/uni_modules/uview-ui/theme.scss'` |
| `No PostCSS Config found in postcss.config.js` | 配置文件为空 | 写入 `postcss-comment` + `autoprefixer` 配置 |
| `Cannot read properties of undefined (reading 'name')`（app-plus） | 页面脚本以变量导出，编译器无法静态取到组件名 | 改为对象字面量导出并显式给 `name` |

## 6. 结论

H5 与 app-plus 两端 `Build complete`，模板/脚本静态校验 0 错误。微信小程序端受 uView SCSS 在 mp 编译链下的兼容问题阻塞，需单独适配。