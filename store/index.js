import Vue from 'vue'
import Vuex from 'vuex'
import __require from '@/internal/runtime'

Vue.use(Vuex)

/**
 * 状态容器。
 * 说明：原始 app-service.js 中 vuex 运行时与 devtools 被整体内联进 8f59/6657 等模块，
 * 未保留可独立反编译的 store 定义（state/mutations 声明），因此这里提供可构建的最小 store 壳。
 * 线上业务状态以各页面组件内部 data 为准（见 pages/*.vue 中原始模块逻辑）。
 */
// familymumber：原始模块 ffde，state.mumberlist 保存家庭成员列表，"我的"页 ActionSheet 读取
const familymumber = __require('ffde').default

export default new Vuex.Store({
  state: {
    tarbar: { value: 0 }
  },
  mutations: {},
  actions: {},
  getters: {},
  modules: {
    familymumber
  }
})
