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

App.mpType = 'app'

const app = new Vue({
  store,
  ...App
})
app.$mount()
