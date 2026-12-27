<template>
<view class="knowledge_total_box">
  <view class="knowledge_search" :style='"padding-top:" + height + "px"'>
    <view class="knowledge_searchbox">
      <view class="knowledge_text" />
      <view class="knowledge_inputArea" :style='{ borderColor: isFocused ? "#1677ff" : "rgba(0, 0, 0, 0.16)" }'>
        <u--image class="knowledge_searchIcon" src="../../static/newImage/search.png" width="32rpx" height="32rpx" />
        <input class="knowledge_input" :value="searchValue" @input="inputValue" @confirm="inputConfirm" @focus="onFocus" @blur="onBlur" />
        <image v-if="searchValue" class="right_clear" @click="clearInput" />
      </view>
    </view>
  </view>
  <view class="main">
    <view class="knowledge_show_box" :style="Object.assign({}, style)" id="knowledge_show_box">
      <SkeletonWrap :show="showSkeleton" />
      <view v-for="(e, i) in data" :key="i" class="knowledge_wrap">
        <view v-if="e.only">
          <ImageWrap :item="e.only" :currentWindowWidth="currentWindowWidth" />
        </view>
        <view v-if="!e.only" class="knowledge_layout">
          <view class="knowledge_layout_left">
            <ImageWrap v-for="(e2, i2) in e.left" :key="i2" :item="e2" :currentWindowWidth="currentWindowWidth" />
          </view>
          <view class="knowledge_layout_right">
            <ImageWrap v-for="(e2, i2) in e.right" :key="i2" :item="e2" :currentWindowWidth="currentWindowWidth" />
          </view>
        </view>
      </view>
    </view>
    <view class="knowledge_empty">
      <u-empty v-if="0 === data.length && !showSkeleton" />
    </view>
    <DefineTarbar />
  </view>
</view>
</template>

<script>
const __safeLog = function () {};
/**
 * knowledgeCenter-index —— 逻辑部分由 app-service.js 原始模块 65401 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} };
(function (t, e, n) {"use strict";(function(t){var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("127e")),a=i(n("7ca3")),o=i(n("ee10")),s=i(n("c2a3")),u=i(n("827c"));function c(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var i=Object.getOwnPropertySymbols(t);e&&(i=i.filter((function(e){return Object.getOwnPropertyDescriptor(t,e).enumerable}))),n.push.apply(n,i)}return n}function l(t){for(var e=1;e<arguments.length;e++){var n=null!=arguments[e]?arguments[e]:{};e%2?c(Object(n),!0).forEach((function(e){(0,a.default)(t,e,n[e])})):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):c(Object(n)).forEach((function(e){Object.defineProperty(t,e,Object.getOwnPropertyDescriptor(n,e))}))}return t}var f={components:{ImageWrap:s.default,SkeletonWrap:u.default},data:function(){return{height:"",style:{top:"0rpx"},show:!1,pageNo:1,pageSize:999,putStatus:!0,data:[],searchValue:void 0,isFocused:!1,currentWindowWidth:0,showSkeleton:!1}},onShow:function(){uni.getStorageSync("token")||uni.navigateTo({url:"/pages/login/index"}),this.getList(),this.$store.dispatch("change_value",1),this.getHeight(),this.getTop()},onPullDownRefresh:function(){},methods:{getList:function(){var e=this,n={pageNo:this.pageNo,pageSize:this.pageSize,putStatus:this.putStatus};this.searchValue&&(n.typeName=this.searchValue),this.data=[],this.showSkeleton=!0,this.$nextTick((function(){var i=400,a=uni.createSelectorQuery().in(e);a.select("#knowledge_show_box").boundingClientRect(function(){var a=(0,o.default)(r.default.mark((function a(o){var s,u,c,f,d,p,h,g;return r.default.wrap((function(r){while(1)switch(r.prev=r.next){case 0:return __safeLog("log","\u5143\u7d20"+o.width," at pages/knowledgeCenter/index.vue:131"),i=o.width,e.currentWindowWidth=o.width,r.next=5,e.$api.knowledgeCenterList(n);case 5:s=r.sent,200===s.code&&(u=s.rows.map((function(t){return l(l({},t),{},{layoutInfo:t.layoutInfo&&JSON.parse(t.layoutInfo)})})),c=u.filter((function(t){return 0==t.locate||void 0==t.locate})),f=u.filter((function(t){return 1==t.locate})),d=f.sort((function(t,e){return t.layoutInfo.y-e.layoutInfo.y})),p=[],h={left:[],right:[],only:void 0},g=!0,d.forEach((function(t,e){if(2!=t.layoutInfo.w)if(g=!1,1==t.layoutInfo.x){var n=(i-36)/2/188*(t.layoutInfo.h-12);h.right.push(l(l({},t),{},{currentHeight:n}))}else{var r=(i-36)/2/188*(t.layoutInfo.h-12);h.left.push(l(l({},t),{},{currentHeight:r}))}else{g||(g=!0,p.push(h),h={left:[],right:[],only:void 0});var a=(i-24)/388*(t.layoutInfo.h-12);p.push({left:[],right:[],only:l(l({},t),{},{currentHeight:a})})}g||e!=d.length-1||(g=!0,p.push(h),h={left:[],right:[],only:void 0})})),c.forEach((function(t){p.push({left:[],right:[],only:l(l({},t),{},{noHeight:!0})})})),e.data=p),e.showSkeleton=!1;case 8:case"end":return r.stop()}}),a)})));return function(t){return a.apply(this,arguments)}}()).exec()}))},getHeight:function(){var t=this;uni.getSystemInfo({success:function(e){t.height=e.statusBarHeight}})},getTop:function(){var t=uni.getSystemInfoSync().screenWidth,e=750*parseInt(this.height)/t;this.style.top=88+e-302+"rpx",this.style.height="calc(".concat(214-e-112,"rpx + 100%)")},showNo:function(t){this.show=t},toWebView:function(t,e){uni.navigateTo({url:"../webview/index?linkVal=".concat(t,"&typeId=").concat(e)})},inputValue:function(t){this.searchValue=t.target.value},inputConfirm:function(t){this.getList()},clearInput:function(){this.searchValue="",this.getList()},onFocus:function(){this.isFocused=!0},onBlur:function(){this.isFocused=!1}}};e.default=f}).call(this,n("f3b9")["default"])}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "knowledgeCenter-index"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 9020 */
.knowledge_total_box .knowledge_search .knowledge_searchbox {height:88rpx;box-sizing:border-box;display:flex;align-items:center}
.knowledge_total_box .knowledge_search .knowledge_searchbox .knowledge_text {min-width:160rpx;height:40rpx;font-size:40rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#151f34;line-height:40rpx;margin-right:24rpx;white-space:nowrap}
.knowledge_total_box .knowledge_search .knowledge_searchbox .knowledge_inputArea {width:518rpx;height:64rpx;background:hsla(0,0%,100%,.6);border:1rpx solid rgba(0,0,0,.16);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);display:flex;align-items:center;padding-left:24rpx;box-sizing:border-box;border-radius:48rpx;position:relative}
.knowledge_total_box .knowledge_search .knowledge_searchbox .knowledge_inputArea .knowledge_searchIcon {margin-right:16rpx}
.knowledge_total_box .knowledge_search .knowledge_searchbox .knowledge_inputArea .knowledge_input {font-size:24rpx}
.knowledge_total_box .knowledge_search .knowledge_searchbox .knowledge_inputArea .right_clear {position:absolute;right:16rpx;width:42rpx;height:42rpx}
.knowledge_total_box .main {position:relative;flex:1}
.knowledge_total_box .knowledge_show_box {width:100%;box-sizing:border-box;height:100%;overflow-y:auto;overflow-x:hidden;padding:0rpx 24rpx;position:absolute;top:0;left:0}
.knowledge_total_box .knowledge_show_box .knowledge_wrap .knowledge_item {box-sizing:border-box;padding:20rpx 0 0 20rpx;width:100%;background-size:contain;background-repeat:no-repeat}
.knowledge_total_box .knowledge_show_box .knowledge_wrap .knowledge_layout {display:flex}
.knowledge_total_box .knowledge_show_box .knowledge_wrap .knowledge_layout .knowledge_layout_left {flex:1;margin-right:24rpx}
.knowledge_total_box .knowledge_show_box .knowledge_wrap .knowledge_layout .knowledge_layout_right {flex:1}
.knowledge_total_box .knowledge_show_box .knowledge_font {width:160rpx;height:44rpx;font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff;line-height:44rpx;margin-bottom:10rpx}
.knowledge_total_box .knowledge_show_box .knowledge_learn {height:34rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:hsla(0,0%,100%,.45);line-height:34rpx}
.knowledge_total_box .knowledge_empty {display:flex;width:100%;justify-content:center;padding-top:300rpx}
</style>
