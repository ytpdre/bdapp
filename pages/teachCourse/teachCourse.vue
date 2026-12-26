<template>
<view class="teachCourse_Box">
  <view v-for="(e, r) in courseList" :key="r" class="teacherCourseItem">
    <view class="teacherCourseTop">
      <text class="teacherCourseLabel">{{ e.danceType }}</text>
      <text class="teacherCourseTitle">{{ e.curriculumName }}</text>
    </view>
    <view class="teacherCourseMid">{{ e.chapter }}</view>
    <view class="teacherCourseBottom">
      <view class="teacherCourseBottomLeft">{{ e.lecturer }}</view>
      <view class="teacherCourseBottomRight">
        <image class="teacherCourseEdit" :src='"/static/newImage/edit.png"' @click="changeShow(e)" />
        <actionover v-if="e.disabled" class="teacherOverBox" :id="e.id" @deleteCourse="deleteCourse(e)" />
      </view>
    </view>
    <view v-if="100 == e.checkState" class="teacherCheck">
      <image :src='"/static/dance/p_suo.png"' />
    </view>
  </view>
  <view class="teacherCourseBtn" @click="goTeacherAwards()" />
  <u-popup :show="show" round="5" mode="center">
    <view class="deleteBox">
      <view class="deleteConfirmFont" />
      <view class="deleteBtn">
        <view class="deleteCancel" @click="changePopShow" />
        <view class="deleteConfirm" @click="confirm" />
      </view>
    </view>
  </u-popup>
</view>
</template>

<script>
/**
 * teachCourse-teachCourse —— 逻辑部分由 app-service.js 原始模块 721a 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("7ca3"));function a(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var i=Object.getOwnPropertySymbols(t);e&&(i=i.filter((function(e){return Object.getOwnPropertyDescriptor(t,e).enumerable}))),n.push.apply(n,i)}return n}function o(t){for(var e=1;e<arguments.length;e++){var n=null!=arguments[e]?arguments[e]:{};e%2?a(Object(n),!0).forEach((function(e){(0,r.default)(t,e,n[e])})):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):a(Object(n)).forEach((function(e){Object.defineProperty(t,e,Object.getOwnPropertyDescriptor(n,e))}))}return t}var s={data:function(){return{courseList:[],show:!1,currentItem:{}}},methods:{changeShow:function(t){var e=this;this.courseList.map((function(n,i){t.id==n.id&&e.$set(e.courseList,i,o(o({},t),{},{disabled:!t.disabled}))}))},deleteCourse:function(t){this.currentItem=t,this.show=!0},goTeacherAwards:function(){uni.navigateTo({url:"/pages/addcourse/addcourse"})},changePopShow:function(){this.show=!1},confirm:function(){var t=this;this.$api.removeCurriculum({id:this.currentItem.id}).then((function(e){200==e.code&&(uni.showToast({icon:"error",title:"\u5220\u9664\u6210\u529f"}),t.courseList=[],t.getList(),t.show=!1)})).catch((function(t){uni.showToast({icon:"error",title:"\u5220\u9664\u5931\u8d25"})})),this.show=!1},getList:function(){var t=this;this.$api.findMyCurriculum().then((function(e){e.data.map((function(e){t.courseList.push(e)}))}))}},onShow:function(){this.courseList=[],this.getList()}};e.default=s}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "teachCourse-teachCourse"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 1c99 */
.scroll-view {background-color:#fff}
.scroll-view::-webkit-scrollbar {display:none}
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
image {width:100%;height:100%}
.page {background:#f2f4f7}
.page .dance_homeTop {background-image:url();background-repeat:no-repeat;background-size:100% 100%;width:100%;height:346rpx;padding:32rpx 24rpx;position:relative;box-sizing:border-box;position:relative}
.page .dance_homeTop .dance_homeIcon {width:100%;height:114rpx;padding:0rpx 24rpx;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between}
.page .dance_homeTop .dance_homeIcon .dance_homeIconItem {width:96rpx;height:114rpx;text-align:center}
.page .dance_homeTop .dance_homeIcon .dance_homeIconItem .dance_homeIconItemImg {width:64rpx;height:64rpx;margin-bottom:16rpx}
.page .dance_homeTop .dance_homeIcon .dance_homeIconItem .dance_homeIconItemFont {font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff;line-height:34rpx}
.page .dance_homeTop .dance_homeSwiperBox {position:absolute;top:170rpx;width:702rpx;height:222rpx;box-sizing:border-box}
.page .dance_homeTop .dance_homeSwiperBox .dance_homeSwiper {width:100%;height:100%}
.page .dance_homeTop .dance_homeSwiperBox .dance_homeSwiper .uni-swiper-dot {width:10rpx;height:10rpx;background:#cbcbcb;border-radius:5rpx;margin-right:8rpx}
.page .dance_homeTop .dance_homeSwiperBox .dance_homeSwiper .uni-swiper-dot-active {width:40rpx;height:10rpx;background:#f4528a;border-radius:5rpx}
.page .dance_homeTop .dance_homeSwiperBox .dance_homeSwiper .dance_homeSwiperItem {width:100%;height:100%}
.page .dance_homeTop .dance_homeSwiperBox .dance_homeSwiper .dance_homeSwiperItem .dance_homeSwiperItemImg {width:100%;height:100%}
.page .dance_homeTalk {width:702rpx;height:240rpx;padding:24rpx;box-sizing:border-box;margin:0 auto;background:#fff;border-radius:8rpx;margin-top:72rpx;margin-bottom:24rpx;overflow:hidden}
.page .dance_homeTalk .dance_homeTalkTitle {display:flex;align-items:center;justify-content:space-between;margin-bottom:24rpx}
.page .dance_homeTalk .dance_homeTalkTitle .dance_homeTalkTitleLeft {font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:36rpx}
.page .dance_homeTalk .dance_homeTalkTitle .dance_homeTalkTitleRight {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777;display:flex;align-items:center;line-height:24rpx}
.page .dance_homeTalk .dance_homeTalkTitle .dance_homeTalkTitleRight .dance_homeTalkTitleArrow {margin-right:4rpx;width:16rpx;height:16rpx}
.page .dance_homeTalk .dance_homeTalkItem {width:100%;height:32%;display:flex;align-items:center;justify-content:space-between}
.page .dance_homeTalk .dance_homeTalkItem .dance_homeTalkItemLeft {display:flex;align-items:center}
.page .dance_homeTalk .dance_homeTalkItem .dance_homeTalkItemLeft .dance_homeTalkItemSign {margin-right:16rpx;height:36rpx;padding:8rpx;box-sizing:border-box;background:#f4528a;border-radius:4rpx;font-size:20rpx;font-family:DingTalk-JinBuTi,DingTalk;font-weight:400;color:#fff;text-align:center}
.page .dance_homeTalk .dance_homeTalkItem .dance_homeTalkItemLeft .dance_homeTalkItemInfo {width:370rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.85);line-height:34rpx;text-overflow:ellipsis;overflow:hidden;word-break:break-all;white-space:nowrap}
.page .dance_homeTalk .dance_homeTalkItem .dance_homeTalkItemRight {font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:28rpx}
.page .dance_teacherRecommand {width:702rpx;height:470rpx;background:#fff;border-radius:8rpx;box-sizing:border-box;margin:0 auto;margin-bottom:24rpx}
.page .dance_teacherRecommand .dance_teacherRemdTop {width:100%;height:82rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;padding:26rpx 24rpx;padding-bottom:14rpx;display:flex;align-items:center;justify-content:space-between}
.page .dance_teacherRecommand .dance_teacherRemdTop .dance_teacherRemdTopLeft {display:flex;align-items:center}
.page .dance_teacherRecommand .dance_teacherRemdTop .dance_teacherRemdTLFont {font-size:36rpx;font-family:DingTalk-JinBuTi,DingTalk;font-weight:400;color:rgba(0,0,0,.85);line-height:42rpx}
.page .dance_teacherRecommand .dance_teacherRemdTop .dance_teacherRemdTopRight {display:flex;align-items:center;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777;line-height:24rpx}
.page .dance_teacherRecommand .dance_teacherRemdTop .dance_teacherRemdTLImgBox {margin-right:8rpx;margin-left:8rpx}
.page .dance_teacherRecommand .dance_teacherRemdTop .dance_teacherRemdTLImgBox .dance_teacherRemdTLImg {width:32rpx;height:32rpx}
.page .dance_teacherRecommand .dance_teacherRemdTop .dance_teacherRemdTLHot {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777;line-height:24rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid {width:702rpx;height:352rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper {height:392rpx;padding-left:24rpx;box-sizing:border-box;background:#fff}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .uni-swiper-dots {top:350rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .uni-swiper-dot {width:10rpx;height:10rpx;background:#cbcbcb;border-radius:5rpx;margin-right:8rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .uni-swiper-dot-active {width:40rpx;height:10rpx;background:#f4528a;border-radius:5rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .uni-swiper-dots-horizontal {width:312rpx;left:50%!important}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem {width:570rpx!important;height:344rpx!important;box-sizing:border-box;padding-top:65rpx;padding-right:24rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox {width:100%!important;padding:26rpx 24rpx;height:258rpx!important;box-sizing:border-box;border-radius:8rpx;border:2rpx solid #fff2f2}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemName {width:100%;height:50rpx;display:flex;align-items:flex-start;position:relative}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemName .dance_swiperItemOne {font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#222;line-height:32rpx;margin-right:8rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemName .dance_swiperItemTwo {width:112rpx;height:36rpx;background:rgba(230,69,82,.05);border-radius:18rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#dd3434;line-height:36rpx;text-align:center;margin-right:8rpx}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemName .dance_swiperItemThree {width:112rpx;height:36rpx;background:rgba(230,69,82,.05);border-radius:18rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#dd3434;line-height:36rpx;text-align:center}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemName .dance_swiperItemFour {position:absolute;right:0;bottom:0}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemZzInfo {width:100%;min-height:32rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:34rpx;margin-bottom:4rpx;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemInfo {width:100%;min-height:62rpx;margin-bottom:4rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:34rpx;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemBtnBox {width:100%;height:60rpx;display:flex;justify-content:right}
.page .dance_teacherRecommand .dance_teacherRemdMid .dance_swiper .dance_swiperItem .dance_siwperItemBox .dance_swiperItemBtnBox .dance_swiperItemBtn {width:112rpx;height:60rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff;line-height:60rpx;text-align:center}
.page .dance_videoRecommand {width:702rpx;height:544rpx;background:#fff;border-radius:8rpx;margin:0 auto;position:relative;margin-bottom:24rpx}
.page .dance_videoRecommand .dance_videoTop {width:100%;height:156rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;display:flex;justify-content:space-between;box-sizing:border-box;padding:24rpx}
.page .dance_videoRecommand .dance_videoTop .dance_videoTitleBox {display:flex}
.page .dance_videoRecommand .dance_videoTop .dance_videoTitleBox .dance_videoTitle {height:50rpx;font-size:36rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);line-height:50rpx;margin-right:16rpx}
.page .dance_videoRecommand .dance_videoTop .dance_videoTitleBox .dance_videoInfo {height:50rpx;line-height:50rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777}
.page .dance_videoRecommand .dance_videoTop .dance_videoTotal {height:50rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777;line-height:50rpx}
.page .dance_videoRecommand .dance_videoBottom {position:absolute;top:106rpx;width:100%;height:428rpx;padding:0rpx 24rpx;box-sizing:border-box}
.page .dance_videoRecommand .dance_videoBottom .video_swiper {width:100%;height:100%}
.page .dance_videoRecommand .dance_videoBottom .video_swiper .video_swiperItem {width:282rpx!important;padding-right:24rpx;box-sizing:border-box;height:100%!important}
.page .dance_videoRecommand .dance_videoBottom .video_swiper .video_swiperItem .video_ImageBox {background-color:#777;border-radius:12rpx;margin-bottom:20rpx;position:relative}
.page .dance_videoRecommand .dance_videoBottom .video_swiper .video_swiperItem .video_ImageBox .video_bfIcon {width:80rpx;height:80rpx;position:absolute;top:50%;left:50%;-webkit-transform:translate(-50%,-50%);transform:translate(-50%,-50%)}
.page .dance_videoRecommand .dance_videoBottom .video_swiper .video_swiperItem .video_title {font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.65);line-height:40rpx;text-overflow:ellipsis;overflow:hidden;word-break:break-all;white-space:nowrap}
.page .dance_videoRecommand .dance_videoBottom .video_swiper .video_swiperItem .video_tag {height:38rpx;padding:4rpx 24rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;border-radius:33rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;display:flex;align-items:center;color:#fff;text-align:center;position:absolute;left:0;bottom:-5rpx}
.page .dance_videoRecommand .dance_videoBottom .video_swiper .video_swiperItem .video_new {width:64rpx;height:28rpx;position:absolute;top:16rpx;left:16rpx}
.page .dance_matchRecommand {width:702rpx;height:830rpx;border-radius:12rpx;background:#fff;position:relative;margin:0 auto;margin-bottom:24rpx}
.page .dance_matchRecommand .dance_matchTop {width:100%;height:156rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;display:flex;justify-content:space-between;box-sizing:border-box;padding:24rpx}
.page .dance_matchRecommand .dance_matchTop .dance_matchFont {display:flex}
.page .dance_matchRecommand .dance_matchTop .dance_matchFont .dance_matchTitle {height:50rpx;font-size:36rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);line-height:50rpx;margin-right:16rpx}
.page .dance_matchRecommand .dance_matchTop .dance_matchFont .dance_matchInfo {height:50rpx;line-height:50rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777}
.page .dance_matchRecommand .dance_matchBottom {width:100%;height:690rpx;position:absolute;top:104rpx;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap}
.page .dance_matchRecommand .dance_matchBottom .match_swiper {width:100%;height:100%}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .uni-swiper-dots {top:680rpx}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .uni-swiper-dot {width:10rpx;height:10rpx;background:#cbcbcb;border-radius:5rpx;margin-right:8rpx}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .uni-swiper-dot-active {width:40rpx;height:10rpx;background:#f4528a;border-radius:5rpx}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .uni-swiper-dots-horizontal {width:312rpx;left:50%!important}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem {width:100%;padding:0rpx 24rpx;box-sizing:border-box}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox {width:100%;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox .match_swiperBxItem {width:49%;height:314rpx;margin-bottom:24rpx}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox .match_swiperBxItem .match_swiperBxItemTop {border-radius:8rpx;margin-bottom:12rpx;background-color:#777;display:flex;align-items:center;justify-content:center;overflow:hidden;box-sizing:border-box}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox .match_swiperBxItem .match_swiperBxItemBottom .match_swiperBxItemBottomFont {width:314rpx;height:80rpx;font-size:28rpx;font-family:PingFangSC,PingFang SC;font-weight:400;color:rgba(0,0,0,.65);line-height:40rpx;margin-bottom:12rpx;word-break:break-all;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox .match_swiperBxItem .match_swiperBxItemBottom .match_swiperBxTimeBox {display:flex;justify-content:space-between;align-items:center}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox .match_swiperBxItem .match_swiperBxItemBottom .match_swiperBxTimeBox .match_swiperBxTimeBoxLeft {font-size:20rpx;font-family:PingFangSC,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:28rpx;flex-shrink:0;margin-right:20rpx}
.page .dance_matchRecommand .dance_matchBottom .match_swiper .match_swiperItem .match_swiperItemBox .match_swiperBxItem .match_swiperBxItemBottom .match_swiperBxTimeBox .match_swiperBxTimeBoxRight {font-size:20rpx;font-family:PingFangSC,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:28rpx;text-overflow:ellipsis;overflow:hidden;word-break:break-all;white-space:nowrap}
.page .dance_instutionRecommand {width:750rpx;border-radius:12rpx;background:#fff;position:relative}
.page .dance_instutionRecommand .dance_instutionTop {background-image:url();background-repeat:no-repeat;background-size:100% 100%;padding:24rpx;width:100%;height:156rpx;box-sizing:border-box;display:flex;justify-content:space-between}
.page .dance_instutionRecommand .dance_instutionTop .dance_institutionFont {height:50rpx;font-size:36rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);line-height:50rpx}
.page .dance_instutionRecommand .dance_instutionTop .dance_institutionTotal {height:50rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777;line-height:50rpx;display:flex;align-items:center}
.page .dance_instutionRecommand .dance_instutionBottom {position:relative;top:-54rpx;padding:0rpx 24rpx;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem {width:338rpx;margin-bottom:24rpx}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionImgBox {position:relative}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionImg {width:338rpx;height:304rpx;background:#fff;border-radius:12rpx 12rpx 0rpx 0rpx}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionAddress {position:absolute;left:24rpx;bottom:24rpx;display:flex;align-items:center;padding:8rpx 16rpx;box-sizing:border-box;border-radius:33rpx;justify-content:center;background-image:url();background-repeat:no-repeat;background-size:100% 100%}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionAddress .dance_instutionAddressImg {width:20rpx;height:20rpx;margin-right:4rpx}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionAddress .dance_instutionAddressFont {height:24rpx;line-height:24rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#fff}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionInfo {width:338rpx;height:196rpx;padding:16rpx;box-sizing:border-box;background:#fff;border-radius:0rpx 0rpx 12rpx 12rpx;border:2rpx solid rgba(0,0,0,.08);position:relative;top:-3px}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionInfo .dance_instutionInfoOne {width:306rpx;min-height:68rpx;font-size:28rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);line-height:38rpx;margin-bottom:14rpx;overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionInfo .dance_instutionInfoTwo {height:26rpx;font-size:18rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:26rpx;margin-bottom:20rpx;text-overflow:ellipsis;overflow:hidden;word-break:break-all;white-space:nowrap}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionInfo .dance_instutionInfoThree {width:100%;overflow:scroll;display:flex;align-items:center}
.page .dance_instutionRecommand .dance_instutionBottom .dance_instutionBottomItem .dance_instutionInfo .dance_instutionInfoThree .dance_instutionInfoTagItem {min-width:96rpx;height:36rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#f4528a;line-height:36rpx;text-align:center;margin-right:8rpx}
.page .dance_header {background-image:url();background-repeat:no-repeat;background-size:100% 100%;position:fixed;top:0;left:0;z-index:100;width:100%;height:176rpx}
.page .dance_home {padding:24upx 32upx;box-sizing:border-box}
.page .dance_home .swiperBig {height:350upx;border-radius:8upx;overflow:hidden}
.page .dance_home .dance_tags {display:flex;justify-content:space-between;margin-top:30upx;padding:0 15upx;box-sizing:border-box}
.page .dance_home .dance_tags .tags_item {display:flex;align-items:center;flex-direction:column}
.page .dance_home .dance_tags .tags_item .tags_img {width:100upx;height:100upx;border-radius:32rpx;display:flex;justify-content:center;align-items:center}
.page .dance_home .dance_tags .tags_item .tags_img image {width:40upx}
.page .dance_home .dance_tags .tags_item .tags_text {font-size:28upx;font-weight:700;margin-top:24upx}
.page .dance_home .dance_notice {margin-top:30upx;border-radius:16upx;box-sizing:border-box}
.page .dance_home .dance_notice .notice_content {background-color:#f7f8f8;border-radius:16upx}
.page .dance_home .dance_notice .notice_tit {display:flex;align-items:center;font-weight:700;font-size:32upx}
.page .dance_home .dance_notice .notice_tit image {margin-right:17upx}
.page .dance_home .dance_notice .swiper {width:calc(100% - 57upx);height:76upx;margin-top:24upx;padding:16upx 30upx}
.page .dance_home .dance_notice .swiper .swiper_notice {color:#675f7a;font-size:28upx;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;display:flex;align-items:center}
.page .dance_home .dance_teacher .teacher_tit {display:flex;justify-content:space-between;align-items:center;font-size:36upx;font-weight:700;margin-top:30upx}
.page .dance_home .dance_teacher .teacher_con::-webkit-scrollbar {display:none}
.page .dance_home .dance_teacher .teacher_con {display:flex;overflow-x:scroll;padding:32upx 0 30upx;box-sizing:border-box}
.page .dance_home .dance_teacher .teacher_con .teacher_item {background:#f7f8f8;border-radius:16upx;padding-bottom:24upx;box-sizing:border-box;margin-right:30upx;text-align:center}
.page .dance_home .dance_teacher .teacher_con .teacher_item .teacher_img {padding:24upx 45upx 0}
.page .dance_home .dance_teacher .teacher_con .teacher_item .teacher_name {width:100%;max-width:200upx;padding:0 20upx;text-align:center;margin:16upx 0 16upx;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.page .dance_home .dance_teacher .teacher_con .teacher_item .teacher_tag {white-space:nowrap;overflow:hidden;text-overflow:ellipsis;width:100%;max-width:200upx;padding:0 20upx;font-size:24upx;text-align:center;color:#675f7a}
.page .dance_home .dance_teacher .teacher_con .teacher_item:nth-last-child(1) {margin-right:0}
.page .dance_home .stayOpen {margin:0 auto;display:flex;flex-direction:column;justify-content:space-around;align-items:center;color:#cac7d1;font-size:30upx}
.page .dance_home .bottomplaceholder {height:120upx}
</style>
