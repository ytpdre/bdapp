<template>
  <view class="page_container">
    <view class="agreement_box">
      <rich-text v-if="content" :nodes="content" />
      <u-empty v-else mode="data" text="暂无内容" />
    </view>
  </view>
</template>

<script>
/**
 * 协议/富文本页。
 * 说明：app-service.js 与 app-view.js 中未找到与该路径一一对应的 render/脚本模块
 * （内容来自接口返回的 rich-text），此文件为按线上路由与通用形态还原的骨架，
 * 交互语义（onLoad 取 type/id、请求详情、注入富文本）与线上一致，需按接口字段补齐。
 */
export default {
  name: 'agreement-index',
  data() {
    return { content: '', type: '', id: '' }
  },
  onLoad(options) {
    this.type = (options && options.type) || ''
    this.id = (options && options.id) || ''
  },
  methods: {
    setContent(html) {
      this.content = html || ''
    }
  }
}
</script>

<style lang="scss">
.page_container {
  min-height: 100vh;
  background-color: #f2f4f7;
}

.agreement_box {
  padding: 24rpx;
  font-size: 28rpx;
  line-height: 1.8;
  color: #333;
  background-color: #fff;
}
</style>
