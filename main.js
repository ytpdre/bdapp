import Vue from 'vue'
import App from './App'
import store from './store'
import uView from '@/uni_modules/uview-ui'

Vue.use(uView)
Vue.config.productionTip = false

// 全局挂载 vuex，页面内通过 this.$store 使用
Vue.prototype.$store = store

// 全局挂载原始 app-service 中的请求封装（模块 a72e 的 default 导出）
import __require from '@/internal/runtime'
const __apiModule = __require('a72e')
Vue.prototype.$api = __apiModule && __apiModule.__esModule ? __apiModule.default : __apiModule

// app-view.js 的 render 语法糖：H5 端没有 uni 的 _$s，这里做等价降级，直接返回静态值
Vue.prototype._$s = function (index, type, value) {
  return value
}

// 预置接口域名等运行期配置，保证直接进入二级页面时请求也带完整域名
const __systemConfig = __require('6c24').system_config || {}
if (!uni.getStorageSync('apiConfigPath')) {
  uni.setStorageSync('apiConfigPath', __systemConfig.apiBaseUrl)
}
if (!uni.getStorageSync('baseWebViewUrl')) {
  uni.setStorageSync('baseWebViewUrl', __systemConfig.baseWebViewUrl)
}

// 未登录时业务接口会以 Promise reject 返回（如 {"code":102,"msg":"未登录"}），
// H5 端补一层兜底，避免未捕获拒绝影响页面渲染
if (typeof window !== 'undefined' && window.addEventListener) {
  window.addEventListener('unhandledrejection', function (e) {
    try { console.warn('[api] unhandled rejection', e && e.reason) } catch (err) {}
    if (e && e.preventDefault) e.preventDefault()
  })
}

App.mpType = 'app'

const app = new Vue({
  store,
  ...App
})
app.$mount()
