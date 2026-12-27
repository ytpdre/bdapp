<template>
<view class="page">
  <view class="dance_top" :style='"padding-top:" + height + "px"'>
    <view class="dance_title">
      <view class="title" />
      <view class="search" :style='{ borderColor: isFocused ? "#1677ff" : "rgba(0, 0, 0, 0.16)" }'>
        <image />
        <input class="knowledge_input" :value="searchValue" @input="inputValue" @confirm="inputConfirm" @focus="onFocus" @blur="onBlur" />
        <image v-if="searchValue" class="right_clear" @click="clearInput" />
      </view>
      <view @click='toWebView("/dynamicDetail")'>
        <image :src="currentUserInfo.headAvatar" />
      </view>
    </view>
    <view class="dance_nav">
      <view class="tabs">
        <DynamicTabs :tabList="tabList" :currentTab="currentTab" :onChange="tabChange" />
      </view>
      <view @click='toWebView("/dynamicPublish")'>
        <image />
      </view>
    </view>
  </view>
  <view class="dance_main">
    <UpdateInfo v-if='"发现" === currentTab && attentionData.total' :data="attentionData" :currentUserId="user_id" />
    <view v-for="(e, i) in list" :key="i" class="user_dynamics">
      <DynamicInfo :data="e" :dataChange="dataChange" :user_id="user_id" :highlightedContent="highlightedContent" />
    </view>
    <CustomLoading v-if="isFirstSearch && 1 == page" :loading="isFirstSearch && 1 == page" />
    <view v-if="!(isFirstSearch && 1 == page)" class="loadingContentText">{{ loadingContentText[loadingType] }}</view>
  </view>
  <DefineTarbar />
</view>
</template>

<script>
const __safeLog = function () {};
/**
 * dance-index —— 逻辑部分由 app-service.js 原始模块 be0f 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} };
(function (t, e, n) {"use strict";(function(t){var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("127e")),a=i(n("af34")),o=i(n("ee10")),s=i(n("4881")),u=i(n("221f")),c=i(n("e377")),l=i(n("5ec7")),f=i(n("e45b")),d={components:{Column:s.default,DynamicTabs:u.default,UpdateInfo:c.default,DynamicInfo:l.default,CustomLoading:f.default},data:function(){return{height:"",tabList:[{name:"\u53d1\u73b0"},{name:"\u5173\u6ce8"}],currentTab:"\u53d1\u73b0",list:[],loadingType:0,loadingContentText:["\u4e0a\u62c9\u52a0\u8f7d\u6570\u636e...","\u52a0\u8f7d\u4e2d...","\u6682\u65e0\u66f4\u591a\u6570\u636e"],page:1,total:0,user_id:null,attentionData:[],searchValue:void 0,highlightedContent:void 0,currentUserInfo:{},isFocused:!1,isFirstSearch:!1}},onShow:function(){this.getHeight();var t=uni.getStorageSync("isFromPreview");t?uni.removeStorageSync("isFromPreview"):(this.page=1,this.list=[],this.getList({}),this.getAttentionDynamicsNotCheck(),this.dynamicUserInfo())},onReachBottom:function(){this.lower()},methods:{tabChange:function(t){uni.getStorageSync("token")||"\u5173\u6ce8"!==t.name||uni.navigateTo({url:"/pages/login/index"}),this.page=1,this.list=[],this.loadingType=1,this.currentTab=t.name,this.getList({})},toWebView:function(t){var e;e="/dynamicDetail"===t?"../webview/index?linkVal="+t+"&user_id=".concat(this.currentUserInfo.id,"&dynamicAccountId=").concat(this.currentUserInfo.id,"&userFrom=tb_app_user"):"../webview/index?linkVal="+t,uni.navigateTo({url:e})},getHeight:function(){var t=this;uni.getSystemInfo({success:function(e){t.height=e.statusBarHeight}})},getList:function(){var e=(0,o.default)(r.default.mark((function e(n){var i,o;return r.default.wrap((function(e){while(1)switch(e.prev=e.next){case 0:return this.loadingType=1,n.currentPage=this.page,n.pageSize=10,this.isFirstSearch=!0,e.prev=4,this.searchValue&&(n.queryContext=this.searchValue),i=this.$api.getDynamicDiscovery,"\u5173\u6ce8"===this.currentTab&&(i=this.$api.getDynamicAttention),e.next=10,i(n);case 10:o=e.sent,200===o.code&&(this.loadingType=0,this.total=o.data.total,this.list=[].concat((0,a.default)(this.list),(0,a.default)(o.data.data)),this.highlightedContent=o.data.highlight,this.list.length===this.total&&(this.loadingType=2)),e.next=17;break;case 14:e.prev=14,e.t0=e["catch"](4),__safeLog("log",e.t0," at pages/dance/index.vue:181"),this.loadingType=2,this.total=this.total||0;case 17:this.isFirstSearch=!1;case 18:case"end":return e.stop()}}),e,this,[[4,14]])})));return function(t){return e.apply(this,arguments)}}(),lower:function(t){if(2===this.loadingType)return this.loadingType=2;this.page+=1,this.getList({})},tabClick:function(t){},dataChange:function(t){this.list=this.list.map((function(e){return e.dynamicId===t.dynamicId?t:e}))},getAttentionDynamicsNotCheck:function(){var t=this;this.$api.getAttentionDynamicsNotCheck().then((function(e){200===e.code&&(t.attentionData=e.data)})).catch((function(){}))},dynamicUserInfo:function(){var t=this;return(0,o.default)(r.default.mark((function e(){var n,i;return r.default.wrap((function(e){while(1)switch(e.prev=e.next){case 0:return e.prev=0,e.next=2,t.$api.refreshToken();case 2:return n=e.sent,200===n.code&&uni.setStorageSync("token",n.data),e.next=6,t.$api.dynamicUserInfo();case 6:i=e.sent,200===i.code&&(t.user_id=i.data.id,t.currentUserInfo=i.data);case 8:case"end":return e.stop();case 9:return e.prev=9,e.t0=e["catch"](0),__safeLog("log",e.t0,"dynamicUserInfo"),e.finish(9)}}),e,null,[[0,9]])})))().catch((function(){}))},inputValue:function(t){this.searchValue=t.target.value},inputConfirm:function(t){this.page=1,this.list=[],this.loadingType=1,this.getList({})},clearInput:function(){this.searchValue="",this.page=1,this.list=[],this.loadingType=1,this.getList({})},onFocus:function(){this.isFocused=!0},onBlur:function(){this.isFocused=!1}}};e.default=d}).call(this,n("f3b9")["default"])}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "dance-index"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 dd89 */
.page .dance_top .dance_title {display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;padding:12rpx 24rpx 0 32rpx}
.page .dance_top .dance_title .title {color:#151f34;font-size:40rpx}
.page .dance_top .dance_title .search {margin:0 24rpx;flex:1;border:1px solid rgba(0,0,0,.16);border-radius:0 30rpx 0 30rpx;background:hsla(0,0%,100%,.6);height:64rpx;display:flex;align-items:center;padding:0 30rpx;position:relative}
.page .dance_top .dance_title .search .knowledge_input {font-size:24rpx}
.page .dance_top .dance_title .search > image {width:32rpx;height:32rpx;margin-right:16rpx}
.page .dance_top .dance_title .search .right_clear {position:absolute;right:16rpx;width:42rpx;height:42rpx}
.page .dance_top .dance_nav {width:100%;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;margin-top:48rpx;padding:0 24rpx}
.page .dance_main {padding:20rpx 24rpx 60rpx}
.page .dance_main .user_dynamics {padding:24rpx;background-color:#fff;border-radius:20rpx;margin-bottom:24rpx}
.page .dance_main .loading {height:300rpx;display:flex;align-items:center;justify-content:center}
.page .loadingContentText {width:100%;text-align:center}
</style>
