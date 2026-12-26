<script>
import { mapState, mapMutations } from 'vuex'

export default {
  globalData: {
    // 还原自 App 全局数据（原始 globalData 见 app-service.js）
    statusBarHeight: 0
  },
  onLaunch() {
    try {
      const info = uni.getSystemInfoSync()
      this.globalData.statusBarHeight = info.statusBarHeight || 0
      this.$store.commit('common/SET_SYSTEM_INFO', info)
    } catch (e) {}
  },
  onShow() {},
  onHide() {}
}
</script>

<style lang="scss">
/* uview-ui 基础样式 */
@import '@/uni_modules/uview-ui/index.scss';

page {
  background-color: #f5f5f5;
  font-size: 28rpx;
  color: #303133;
  font-family: -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
}
</style>
