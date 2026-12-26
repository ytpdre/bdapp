<template>
<view class="page_container">
  <view class="page_container_header">
    <NavigationTitle title="用户反馈" backType="tosetting" :slotStyle="slotStyle" />
  </view>
  <view class="page_container_content">
    <view class="title" />
    <view v-if="dataSource.length > 0">
      <scroll-view class="scroll_container">
        <view v-for="(e, i) in dataSource" :key="i">
          <view class="item">
            <view class="time">{{ e.modifyTime }}</view>
            <view class="title">
              <image />
              <view class="text">{{ e.title }}</view>
            </view>
            <view class="phoneType">
              <view class="text" />
              <view>{{ e.model }}</view>
            </view>
            <view class="msgBox">
              <view class="myInfo">
                <view class="text" />
                {{ e.content }}
              </view>
              <view class="sysInfo">
                <view class="text" />
                {{ e.feedback || "--" }}
              </view>
            </view>
          </view>
        </view>
      </scroll-view>
    </view>
    <view v-if="!(dataSource.length > 0)">
      <view class="page_container_content_noData">
        <image class="not_data" />
        <text />
      </view>
    </view>
    <view class="addIcon">
      <image @click="skipAdd" />
    </view>
  </view>
</view>
</template>

<script>
/**
 * feedbackAdvice-index —— 逻辑部分由 app-service.js 原始模块 a7d7 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("127e")),a=i(n("af34")),o=i(n("ee10")),s=i(n("7ca3")),u=i(n("b249")),c=n("8f59");function l(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var i=Object.getOwnPropertySymbols(t);e&&(i=i.filter((function(e){return Object.getOwnPropertyDescriptor(t,e).enumerable}))),n.push.apply(n,i)}return n}function f(t){for(var e=1;e<arguments.length;e++){var n=null!=arguments[e]?arguments[e]:{};e%2?l(Object(n),!0).forEach((function(e){(0,s.default)(t,e,n[e])})):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):l(Object(n)).forEach((function(e){Object.defineProperty(t,e,Object.getOwnPropertyDescriptor(n,e))}))}return t}var d={components:{NavigationTitle:u.default},computed:f({},(0,c.mapGetters)(["loadingContentText"])),data:function(){var t;return{slotStyle:(t={color:"#000",fontSize:"18px",fontFamily:"PingFangSC - RegularPingFang SC",fontWeight:400},(0,s.default)(t,"color","#1A1A1A"),(0,s.default)(t,"lineHeight","18px"),t),dataSource:[],paramsProject:{current:1,pageSize:10},paramsTotal:0,moreStatus:"more",showLoading:!1}},onLoad:function(){this.isShowLoading=!0,this.dataSource=[],this.paramsProject.current=1,this.getDataSource()},onShow:function(){this.isShowLoading=!0,this.dataSource=[],this.paramsProject.current=1,this.getDataSource()},onReachBottom:function(){if(this.isShowLoading=!1,this.dataSource.length==this.paramsTotal)return uni.showToast({icon:"none",title:"\u6682\u65e0\u66f4\u591a\u6570\u636e"}),void(this.moreStatus="noMore");this.getDataSource()},methods:{getDataSource:function(){var t=arguments,e=this;return(0,o.default)(r.default.mark((function n(){var i,o,s,u,c,l;return r.default.wrap((function(n){while(1)switch(n.prev=n.next){case 0:return t.length>0&&void 0!==t[0]?t[0]:"",i={},e.moreStatus="loading",e.isShowLoading&&uni.showLoading({title:"\u52a0\u8f7d\u4e2d"}),o=f({},e.paramsProject),n.next=7,e.$api.getFeedbackList(o).then((function(t){i=t,uni.hideLoading()})).catch((function(t){uni.hideLoading()}));case 7:e.showLoading=!1,200==i.code&&(s=i.data,u=s.records,c=s.current,l=s.total,c==e.paramsProject.current&&(e.paramsProject.current++,e.dataSource=[].concat((0,a.default)(e.dataSource),(0,a.default)(u))),e.moreStatus="",e.paramsTotal=l);case 9:case"end":return n.stop()}}),n)})))()},skipAdd:function(){uni.navigateTo({url:"./addAdvice"})}}};e.default=d}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "feedbackAdvice-index"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 20de */
:export {theme:#4c64fe;auxiliary_a:#ff661a;auxiliary_b:#3dc637;auxiliary_g:#54cc4f;caption:#575972;tips_size:28upx}
:export {theme:#4c64fe;auxiliary_a:#ff661a;auxiliary_b:#3dc637;auxiliary_g:#54cc4f;caption:#575972;tips_size:28upx}
view,
text {line-height:1;font-family:"'PingFang SC','Arial'";box-sizing:border-box}
._flex {display:flex}
._flex_content {justify-content:space-between;align-items:center}
._flex_grow {flex:1}
.text-overflow {overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.page_container {height:100%}
.input_placeholder {color:#cad0dc;font-size:30upx;font-weight:400}
.page_container {display:flex;flex-direction:column}
.page_container {width:100%;background-color:#f6f7f9;min-height:100vh}
.page_container_header {color:#05082e;background-color:#fff}
.page_container_content {background-color:#f6f7f9;padding:32upx}
.page_container_content_noData {display:flex;align-items:center;justify-content:center;flex-direction:column;width:100%;position:absolute;left:50%;top:50%;-webkit-transform:translate(-50%,-50%);transform:translate(-50%,-50%)}
.page_container_content_noData .not_data {width:60%;margin-bottom:48upx}
.page_container_content_noData text {color:#b3b9c7;font-size:24upx}
.page_container_content .title {font-size:36upx;font-weight:700;color:#575972;margin-bottom:30upx}
.page_container_content .item {padding:32upx;width:100%;background-color:#fff;border-radius:10upx;margin-bottom:20upx}
.page_container_content .item .text {white-space:nowrap}
.page_container_content .item .time {text-align:right;font-size:24upx;color:#b3b9c7;font-weight:400}
.page_container_content .item .title {display:flex;align-items:center}
.page_container_content .item .title image {width:42upx;margin-top:4upx}
.page_container_content .item .title .text {margin-left:18upx;font-size:36upx;font-weight:700;color:#05082e}
.page_container_content .item .phoneType {margin:26upx 60upx;font-size:30upx;font-weight:400;color:#05082e;display:flex;align-items:flex-start;line-height:40upx}
.page_container_content .item .msgBox {padding:32upx;background-color:#f6f7f9;border-radius:10upx;color:#575972;font-size:28upx;line-height:40upx}
.page_container_content .item .msgBox .myInfo {display:flex;align-items:flex-start}
.page_container_content .item .msgBox .sysInfo {display:flex;align-items:flex-start;margin-top:20upx;color:#05082e;font-weight:400}
.page_container_content .addIcon {position:fixed;top:80%;right:32upx}
.page_container_content .addIcon image {width:98upx}
</style>
