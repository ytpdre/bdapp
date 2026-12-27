<template>
<view>
  <view class="dynamics_top">
    <u-avatar class="avatar" :src="data.logo" @click='toWebView("/dynamicDetail")' />
    <view class="dynamics_info">
      <view class="dynamics_name">
        <text class="title">{{ data.institutionName || data.userName }}</text>
        <view v-if="data.officialFlag" class="official" />
      </view>
      <text class="date">{{ data.publishDate }}</text>
    </view>
    <u-button v-if="!data.attentionFlag" class="custom-style" size="mini" @click="dynamicAttention">
      <image />
      <text class="follow" />
    </u-button>
    <u-button v-if="!(!data.attentionFlag)" class="custom-style focused" size="mini" @click="dynamicCancelAttention">
      <image />
      <text class="follow" />
    </u-button>
  </view>
  <view class="dynamics_content">
    <rich-text v-if="highlightedContent" :nodes="highlightedText" />
    <TextEllipsis v-if="!highlightedContent" :longText="highlightedText" line="4" expandText="展开" foldText="收起" />
  </view>
  <view v-if="data.dynamicMediaList.length" class="grid-container">
    <view v-for="(e, i) in getImgList" :key="i" class="grid-item">
      <image class="image" :src="e.mediaUrl" @click="previewImage(i)" />
      <view v-if="isVideoDynamic" class="videoPlay" :style='{ background: 1 == data.dynamicMediaList.length && isVideoDynamic ? "#b5b5b5" : "transparent" }' @click="videoPlay(e)">
        <image />
      </view>
      <view v-if="!more && data.dynamicMediaList.length > 3 && 2 === i" class="desc" @click="moreImage">
        <text />
        <text>{{ data.dynamicMediaList.length }}</text>
      </view>
    </view>
  </view>
  <view class="upvote">
    <image v-if="!data.isFabulous" @click="dynamicUpvote(data.dynamicId)" />
    <image v-if="!(!data.isFabulous)" @click="dynamicCancelUpvote(data.dynamicId)" />
    <text class="number" :style='{ color: data.isFabulous ? "rgb(225, 65, 35, 0.7)" : "rgb(181, 181, 181)" }'>{{ data.likeCount || "赞" }}</text>
  </view>
</view>
</template>

<script>
const __safeLog = function () {};
/**
 * dance-DynamicInfo —— 逻辑部分由 app-service.js 原始模块 684b 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} };
(function (t, e, n) {"use strict";(function(t){var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("7ca3")),a=i(n("a2cf"));function o(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var i=Object.getOwnPropertySymbols(t);e&&(i=i.filter((function(e){return Object.getOwnPropertyDescriptor(t,e).enumerable}))),n.push.apply(n,i)}return n}function s(t){for(var e=1;e<arguments.length;e++){var n=null!=arguments[e]?arguments[e]:{};e%2?o(Object(n),!0).forEach((function(e){(0,r.default)(t,e,n[e])})):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):o(Object(n)).forEach((function(e){Object.defineProperty(t,e,Object.getOwnPropertyDescriptor(n,e))}))}return t}var u={name:"DynamicInfo",props:["data","dataChange","user_id","highlightedContent"],components:{TextEllipsis:a.default},data:function(){return{more:!1,videoFile:{},isVideoDynamic:!1}},computed:{getImgList:function(){var t=this.data.dynamicMediaList[0].mediaName.endsWith(".mp4")||this.data.dynamicMediaList[0].mediaName.endsWith(".MP4");return this.data.videoFlag||this.data.dynamicMediaList.length>=1&&t?(this.videoFile=this.data.dynamicMediaList[0],this.isVideoDynamic=!0,1===this.data.dynamicMediaList.length?[{}]:this.data.dynamicMediaList.slice(1)):(this.isVideoDynamic=!1,this.more?this.data.dynamicMediaList:this.data.dynamicMediaList.slice(0,3))},highlightedText:function(){if(this.highlightedContent){var t=new RegExp("(".concat(this.highlightedContent,")"),"gi"),e=this.data.content.replace(t,'<span style="background: #bedbf0">$1</span>');return e}return this.data.content}},methods:{toWebView:function(t){var e=this.data,n=e.accountId,i=e.appUserPublishFlag;uni.navigateTo({url:"../webview/index?linkVal="+t+"&user_id=".concat(this.user_id,"&dynamicAccountId=").concat(n,"&userFrom=").concat(i?"tb_app_user":"sys_account")})},moreImage:function(){this.more=!0},previewImage:function(t){uni.previewImage({current:t,urls:this.data.dynamicMediaList.map((function(t){return t.mediaUrl}))}),uni.setStorageSync("isFromPreview",!0)},videoPlay:function(e){__safeLog("log",this.videoFile," at pages/dance/DynamicInfo.vue:184"),uni.navigateTo({url:"../webview/index?linkVal=videoListClass&tag=&title=".concat(this.videoFile.mediaName,"&likeNum&url=").concat(this.videoFile.mediaUrl)})},dynamicUpvote:function(t){var e=this;if(!uni.getStorageSync("token"))return uni.showToast({title:"\u8bf7\u5148\u767b\u5f55",icon:"none"});this.$api.dynamicUpvote({id:t}).then((function(t){if(200===t.code){var n=uni.$u.deepClone(e.data);e.dataChange(s(s({},n),{},{isFabulous:!n.isFabulous,likeCount:n.likeCount+1}))}}))},dynamicCancelUpvote:function(t){var e=this;if(!uni.getStorageSync("token"))return uni.showToast({title:"\u8bf7\u5148\u767b\u5f55",icon:"none"});this.$api.dynamicCancelUpvote({id:t}).then((function(t){if(200===t.code){var n=uni.$u.deepClone(e.data);e.dataChange(s(s({},n),{},{isFabulous:!n.isFabulous,likeCount:n.likeCount-1}))}}))},dynamicAttention:function(t){var e=this;if(!uni.getStorageSync("token"))return uni.showToast({title:"\u8bf7\u5148\u767b\u5f55",icon:"none"});this.$api.dynamicAttention({userBeingFollowedId:this.data.accountId,userFrom:this.data.appUserPublishFlag?"tb_app_user":"sys_account"}).then((function(t){if(200===t.code){var n=uni.$u.deepClone(e.data);e.dataChange(s(s({},n),{},{attentionFlag:!n.attentionFlag}))}}))},dynamicCancelAttention:function(t){var e=this;if(!uni.getStorageSync("token"))return uni.showToast({title:"\u8bf7\u5148\u767b\u5f55",icon:"none"});this.$api.dynamicCancelAttention({userBeingFollowedId:this.data.accountId,userFrom:this.data.appUserPublishFlag?"tb_app_user":"sys_account"}).then((function(t){if(200===t.code){var n=uni.$u.deepClone(e.data);e.dataChange(s(s({},n),{},{attentionFlag:!n.attentionFlag}))}}))}},onShow:function(){}};e.default=u}).call(this,n("f3b9")["default"])}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "dance-DynamicInfo"
// 作为独立页面直接打开时没有传入 props，做空值兜底，避免 data.logo / dynamicMediaList 报错
const __emptyData = function () {
  return { dynamicMediaList: [], content: "", dynamicId: null, accountId: null, isFabulous: false, attentionFlag: false }
}
__options.props = {
  data: { type: Object, default: __emptyData },
  dataChange: { type: Function, default: function () { return function () {} } },
  user_id: { type: [String, Number], default: null },
  highlightedContent: { type: String, default: "" }
}
const __computed = __options.computed || (__options.computed = {})
const __rawImgList = __computed.getImgList
__computed.getImgList = function () {
  const d = this.data || {}
  if (!d.dynamicMediaList || !d.dynamicMediaList.length) {
    this.isVideoDynamic = false
    return []
  }
  return __rawImgList.call(this)
}
const __rawHighlighted = __computed.highlightedText
__computed.highlightedText = function () {
  const d = this.data || {}
  if (!d.content) return ""
  return __rawHighlighted.call(this)
}
__options.onLoad = function (query) {
  const q = query || {}
  if (!q.id && !q.dynamicId) {
    uni.showToast({ title: "请从舞圈列表进入动态详情", icon: "none" })
    setTimeout(function () {
      uni.switchTab({ url: "/pages/dance/index" })
    }, 1200)
  }
}

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 67c1 */
.dynamics_top .dynamics_info .date {color:rgba(0,0,0,.45);font-size:20rpx}
.dynamics_top .custom-style {width:120rpx;height:56rpx;border-radius:28rpx;color:#f4528a;border-color:#f4528a;display:flex;align-items:center;justify-content:center}
.dynamics_top .custom-style .follow {padding-top:5rpx}
.dynamics_top .focused {width:120rpx;color:rgba(0,0,0,.25);border-color:rgba(0,0,0,.25)}
.dynamics_content {margin-top:28rpx;font-size:26rpx;line-height:1.5}
.grid-container {margin-top:24rpx;display:grid;grid-template-columns:repeat(3,1fr);gap:20rpx}
.grid-container .grid-item {width:100%;height:0;padding-bottom:100%;position:relative}
.grid-container .desc {position:absolute;width:206rpx;height:206rpx;background-color:rgba(0,0,0,.2);top:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;font-size:20rpx}
.grid-container .videoPlay {position:absolute;width:206rpx;height:206rpx;top:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.grid-container .image {width:206rpx;height:206rpx;object-fit:cover}
.upvote {margin-top:24rpx;display:flex;align-items:center;justify-content:center}
.upvote .number {margin-left:16rpx;font-size:28rpx}
</style>
