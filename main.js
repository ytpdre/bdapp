import Vue from 'vue'
import App from './App'
import store from './store'
import uView from '@/uni_modules/uview-ui'

Vue.use(uView)
Vue.config.productionTip = false

// 全局挂载 vuex，页面内通过 this.$store 使用
Vue.prototype.$store = store

App.mpType = 'app'

const app = new Vue({
  store,
  ...App
})
app.$mount()
