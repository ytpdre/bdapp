<template>
<view class="newmy_total_box">
  <view class="newmy_box">
    <view class="box_top" :style='"padding-top:" + height + "px"'>
      <view class="box_top_setting">
        <image class="box_top_message" :src='"/static/newImage/kefpng.png"' @click='toWebView("/myChannel")' />
        <image class="box_top_setIcon" :src='"/static/newImage/setting.png"' @click='toWebView("/setting")' />
      </view>
      <view class="box_top_nameArea">
        <view v-if="is_login" class="box_top_headImage" @click="showModal(1)">
          <image :src="info.headAvatar" />
        </view>
        <view v-if="!is_login" class="box_top_nologinHeadImage">
          <image class="box_top_nologinHeadImage_img" :src='"/static/newImage/header_default@2x.png"' />
        </view>
        <view v-if="is_login" class="box_top_info">
          <view class="box_top_infotop">
            <view class="box_top_infoname">{{ info.fullName }}</view>
            <view :class='realName ? "box_top_btn_hasrealname" : "box_top_btn"' @click='!realName && toWebView("/homeRealName/4")'>{{ realName ? "已实名认证" : "实名认证" }}</view>
          </view>
          <view class="box_top_infobottom" @click='toWebView("/userInfo", true)'>
            <image :src='"/static/newImage/editimage.png"' />
            <text class="box_top_profile" />
          </view>
        </view>
        <view v-if="!is_login" class="box_top_noLoginInfo" @click="showModal(2)">
          <view class="box_top_nologinTop" />
        </view>
      </view>
      <view class="box_top_Controls">
        <view class="box_top_crtleft" @click='toWebView("/certificate", true)'>
          <view class="box_top_crtleft_left">
            <view class="box_top_certificamanage" />
            <view class="box_top_lookInfo">
              <view class="box_top_lookcertifica" />
              <view class="box_top_arrow" />
            </view>
          </view>
          <view class="box_top_crtleft_right" />
        </view>
        <view class="box_top_crtright" @click="manageFamilyMumber(true)">
          <view class="box_top_crtright_left">
            <view class="box_top_homemanage" />
            <view class="box_top_lookInfo">
              <view class="box_top_home" />
              <view class="box_top_arrow" />
            </view>
          </view>
          <view class="box_top_crtright_right" />
        </view>
      </view>
    </view>
    <view v-if="is_teacher" class="box_teacher">
      <view class="box_teacher_inner">
        <view v-for="(e, n) in teacherList" :key="e.id" class="box_teacher_item" @click="goTeacher(e.path)">
          <image class="box_teacher_image" :src="e.icon" />
          <view class="box_teacher_font">{{ e.text }}</view>
        </view>
      </view>
    </view>
    <view class="box_bottom">
      <view class="box_featureArea">
        <view class="box_featureTitle" />
        <view class="box_featrueList" @click='toWebView("/newsCenter/2")'>
          <view class="box_featrueLeft">
            <view class="box_featrueImage box_oneImage" />
            <view class="box_featrueText" />
          </view>
          <image class="box_featruearrowImage" :src='"/static/newImage/more.png"' />
        </view>
        <view class="box_featrueList" @click='toWebView("/userInfo", true)'>
          <view class="box_featrueLeft">
            <view class="box_featrueImage box_twoImage" />
            <view class="box_featrueText" />
          </view>
          <image class="box_featruearrowImage" :src='"/static/newImage/more.png"' />
        </view>
        <view class="box_featrueList" @click='toWebView("/thumbs", true)'>
          <view class="box_featrueLeft">
            <view class="box_featrueImage box_threeImage" />
            <view class="box_featrueText" />
          </view>
          <image class="box_featruearrowImage" :src='"/static/newImage/more.png"' />
        </view>
        <view class="box_featrueList box_lastList" @click='toWebView("/myCollect", true)'>
          <view class="box_featrueLeft">
            <view class="box_featrueImage box_collectImage" />
            <view class="box_featrueText" />
          </view>
          <image class="box_featruearrowImage" :src='"/static/newImage/more.png"' />
        </view>
      </view>
    </view>
    <view class="box_talk">
      <view class="box_talk_inner">
        <view class="box_talk_left">
          <image :src='"/static/newImage/kf.png"' />
          <view class="box_talk_connect" />
        </view>
        <view class="box_talk_right" @click='toWebView("/myChannel")' />
      </view>
    </view>
  </view>
  <DefineTarbar />
  <view v-if="look_img" class="look_img" @click='look_img = ""' @touchmove="stopPropagation(), preventDefault()">
    <image :src="look_img" />
  </view>
  <ActionSheet :show="managefamilyShow" :List="$store.state.familymumber.mumberlist" @manageFamilyMumber="manageFamilyMumber" />
</view>
</template>

<script>
/**
 * my-index —— 逻辑部分由 app-service.js 原始模块 b405 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("7ca3")),a={data:function(){var t;return t={realName:!1,height:"",managefamilyShow:!1,honor:[],curriculum:[],info:{},is_login:!1},(0,r.default)(t,"height",""),(0,r.default)(t,"look_img",""),(0,r.default)(t,"honorColor",["#F4F3FA","#F2F5FA"]),(0,r.default)(t,"is_teacher",!1),(0,r.default)(t,"menu",[{text:"\u4e2a\u4eba\u8d44\u6599",icon:"../../static/dance/xiaoren.png",width:"16",path:"/userInfo",login:!0},{text:"\u6d88\u606f\u4e2d\u5fc3",icon:"../../static/dance/youjian.png",width:"20",path:"/newsCenter/2"},{text:"\u6211\u7684\u8bc1\u4e66",icon:"../../static/dance/zhengshu.png",width:"13",path:"/certificate",login:!0},{text:"\u6211\u7684\u70b9\u8d5e",icon:"../../static/dance/menu4.png",width:"14",path:"/thumbs",login:!0}]),(0,r.default)(t,"teacherList",[{id:0,icon:"../../static/newImage/teacher4.png",text:"\u4e2a\u4eba\u76f8\u518c",path:"/album"},{id:1,icon:"../../static/newImage/teacher3.png",text:"\u4e2a\u4eba\u7b80\u4ecb",path:"/userInfo"},{id:2,icon:"../../static/newImage/teacher2.png",text:"\u83b7\u5f97\u5956\u9879",path:"../awards/awards"},{id:3,icon:"../../static/newImage/teacher1.png",text:"\u6267\u6559\u8bfe\u7a0b",path:"../teachCourse/teachCourse"}]),t},onShow:function(){var t=this;this.getHeight(),this.$store.dispatch("change_value",3),this.$api.getTeacherDetails({userId:uni.getStorageSync("user_id")}).then((function(e){t.is_teacher=2===e.data.userType||!1,t.realName=0!==e.data.userType,t.is_login=!0,e.data.photoAlbum&&e.data.photoAlbum.unshift("add"),t.info=e.data,0!==e.data.userType?t.$store.dispatch("getMumberInfo"):t.$store.dispatch("resetMumberInfo")})).catch((function(e){102===e.data.code&&(t.is_login=!1)}))},methods:{getHeight:function(){var t=this;uni.getSystemInfo({success:function(e){t.height=e.statusBarHeight}})},manageFamilyMumber:function(t){return uni.getStorageSync("token")?this.realName?void(this.managefamilyShow=t):uni.navigateTo({url:"../webview/index?linkVal=/homeRealName/4"}):uni.navigateTo({url:"../login/index"})},toWebView:function(t,e){return e&&!uni.getStorageSync("token")?uni.navigateTo({url:"../login/index"}):"/certificate"!==t||this.realName?void uni.navigateTo({url:"../webview/index?linkVal="+t}):uni.navigateTo({url:"../webview/index?linkVal=/homeRealName/4"})},goTeacher:function(t){"/userInfo"==t?this.toWebView(t,!0):"/album"==t?this.toWebView(t):uni.navigateTo({url:t})},showModal:function(t){return 1===t?this.look_img=this.info.headAvatar:2!==t||this.is_login?void 0:uni.showModal({content:"\u662f\u5426\u53bb\u767b\u5f55",complete:function(t){if(t.confirm)return uni.navigateTo({url:"../login/index"})}})}}};e.default=a}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "my-index"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 40a6 */
.newmy_box .box_top .box_top_setting {padding-top:8rpx;box-sizing:border-box;height:88rpx;margin-bottom:24rpx;display:flex;align-items:center;justify-content:flex-end}
.newmy_box .box_top .box_top_setting .box_top_message {width:48rpx;height:48rpx;margin-right:30rpx}
.newmy_box .box_top .box_top_setting .box_top_setIcon {width:48rpx;height:48rpx}
.newmy_box .box_top .box_top_nameArea {box-sizing:border-box;display:flex;align-items:center;padding-left:8rpx;margin-bottom:32rpx}
.newmy_box .box_top .box_top_nameArea .box_top_headImage {width:134rpx;height:134rpx;margin-right:32rpx}
.newmy_box .box_top .box_top_nameArea .box_top_headImage image {width:134rpx;height:134rpx;border-radius:50%}
.newmy_box .box_top .box_top_nameArea .box_top_nologinHeadImage {width:134rpx;height:134rpx;border-radius:50%;margin-right:32rpx}
.newmy_box .box_top .box_top_nameArea .box_top_nologinHeadImage .box_top_nologinHeadImage_img {width:134rpx;height:134rpx;border-radius:50%}
.newmy_box .box_top .box_top_nameArea .box_top_info {width:702rpx}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infotop {display:flex;margin-bottom:14rpx;justify-content:space-between}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infotop .box_top_infoname {height:50rpx;line-height:50rpx;font-size:36rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85)}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infotop .box_top_btn {width:142rpx;height:58rpx;text-align:center;line-height:58rpx;text-align:58rpx;border-radius:33rpx;border:1rpx solid #fff;font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff;background-image:url();background-repeat:no-repeat;background-size:100% 100%}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infotop .box_top_btn_hasrealname {width:142rpx;height:58rpx;text-align:center;line-height:58rpx;text-align:58rpx;font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infobottom {display:flex;align-items:center;margin-bottom:28rpx}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infobottom image {width:32rpx;height:32rpx;margin-right:2rpx}
.newmy_box .box_top .box_top_nameArea .box_top_info .box_top_infobottom .box_top_profile {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.65)}
.newmy_box .box_top .box_top_Controls {width:702rpx;height:134rpx;background:#fff;box-sizing:border-box;padding-top:30rpx;padding-bottom:30rpx;padding-left:24rpx;padding-right:36rpx;border-radius:25rpx;display:flex;align-items:center;justify-content:space-between}
.newmy_box .box_top .box_top_Controls .box_top_crtleft {display:flex;align-items:center;justify-content:space-between}
.newmy_box .box_top .box_top_Controls .box_top_crtleft .box_top_crtleft_left {margin-right:28rpx}
.newmy_box .box_top .box_top_Controls .box_top_crtleft .box_top_crtleft_left .box_top_certificamanage {width:112rpx;height:40rpx;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#333;margin-bottom:6rpx}
.newmy_box .box_top .box_top_Controls .box_top_crtleft .box_top_crtleft_left .box_top_lookcertifica {height:28rpx;line-height:28rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#fe6023;margin-right:8rpx}
.newmy_box .box_top .box_top_Controls .box_top_crtleft .box_top_crtleft_right {width:68rpx;height:68rpx;border-radius:50%;background:url();background-repeat:no-repeat;background-size:100% 100%}
.newmy_box .box_top .box_top_Controls .box_top_crtright {display:flex;align-items:center}
.newmy_box .box_top .box_top_Controls .box_top_crtright .box_top_crtright_left {margin-right:28rpx;width:168rpx}
.newmy_box .box_top .box_top_Controls .box_top_crtright .box_top_crtright_left .box_top_homemanage {width:168rpx;height:40rpx;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#333;margin-bottom:6rpx}
.newmy_box .box_top .box_top_Controls .box_top_crtright .box_top_crtright_left .box_top_home {height:28rpx;line-height:28rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#fe6023;margin-right:8rpx}
.newmy_box .box_top .box_top_Controls .box_top_crtright .box_top_crtright_right {width:68rpx;height:68rpx;border-radius:50%;background:url();background-repeat:no-repeat;background-size:100% 100%}
.newmy_box .box_teacher {margin-bottom:24rpx;padding:0rpx 24rpx}
.newmy_box .box_teacher .box_teacher_inner {width:702rpx;height:194rpx;background:#fff;border-radius:20rpx;display:flex;justify-content:space-around;align-items:center}
.newmy_box .box_teacher .box_teacher_inner .box_teacher_item {height:130rpx;text-align:center}
.newmy_box .box_teacher .box_teacher_inner .box_teacher_item .box_teacher_image {width:80rpx;height:80rpx;margin-bottom:16rpx}
.newmy_box .box_teacher .box_teacher_inner .box_teacher_item .box_teacher_font {height:34rpx;font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#333;line-height:34rpx}
.newmy_box .box_bottom {padding:0rpx 24rpx}
.newmy_box .box_bottom .box_featureArea {width:702rpx;height:474rpx;background:#fff;border-radius:12rpx;padding-left:24rpx;padding-top:24rpx;padding-right:24rpx;box-sizing:border-box}
.newmy_box .box_bottom .box_featureArea .box_featureTitle {width:128rpx;height:44rpx;font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);margin-bottom:8rpx}
.newmy_box .box_bottom .box_featureArea .box_featrueList {height:98rpx;display:flex;align-items:center;justify-content:space-between;border-bottom:2rpx solid rgba(0,0,0,.06)}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft {display:flex;align-items:center}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft .box_featrueText {height:40rpx;line-height:40rpx;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.65)}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft .box_featrueImage {box-sizing:border-box;width:48rpx;height:48rpx;padding:6rpx;margin-right:30rpx}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft .box_oneImage {background:url();background-repeat:no-repeat;background-size:100% 100%}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft .box_twoImage {background:url();background-repeat:no-repeat;background-size:100% 100%}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft .box_threeImage {background:url();background-repeat:no-repeat;background-size:100% 100%}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featrueLeft .box_collectImage {background:url();background-repeat:no-repeat;background-size:90% 90%;background-position:50%}
.newmy_box .box_bottom .box_featureArea .box_featrueList .box_featruearrowImage {width:32rpx;height:32rpx}
.newmy_box .box_bottom .box_featureArea .box_lastList {margin-bottom:32rpx}
.newmy_box .box_top_lookInfo {display:flex;align-items:center}
.newmy_box .box_top_lookInfo .box_top_arrow {width:8rpx;height:8rpx;border-top:1rpx solid #fe6023;border-right:1rpx solid #fe6023;-webkit-transform:rotate(45deg);transform:rotate(45deg)}
.newmy_box .box_talk {width:700rpx;height:120rpx;background:#fff;border-radius:60rpx;padding:24rpx;position:absolute;bottom:128rpx;left:50%;-webkit-transform:translate(-50%);transform:translate(-50%);display:flex;align-items:center;box-sizing:border-box}
.newmy_box .box_talk .box_talk_inner {width:100%;height:72rpx;display:flex;align-items:center;justify-content:space-between}
.newmy_box .box_talk .box_talk_inner .box_talk_left {display:flex;align-items:center}
.newmy_box .box_talk .box_talk_inner .box_talk_left image {width:72rpx;height:72rpx;margin-right:26rpx}
.newmy_box .box_talk .box_talk_inner .box_talk_left .box_talk_connect {font-size:28rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.65)}
.newmy_box .box_talk .box_talk_inner .box_talk_right {width:120rpx;height:58rpx;line-height:58rpx;text-align:center;border-radius:33rpx;background:url();background-repeat:no-repeat;background-size:100% 100%;font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff}
</style>
