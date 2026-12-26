<template>
<view class="institutionDetailBox">
  <u-navbar v-if="tarbarShow" title="机构详情" :autoBack="true" @leftClick="leftClick" />
  <view class="institutionDetailbg" :style='{ marginBottom: 42 * parseInt(maxCer.length / 4 + 1) + 125 + 36 + "rpx" }'>
    <swiper class="institutionDetail_swiper" @change="changeNum">
      <swiper-item v-for="(e, n) in institutionImage" :key="e.id" class="institutionDetail_swiperItem">
        <image class="institutionDetail_swiperItemImg" :src="e.img" />
      </swiper-item>
    </swiper>
    <view class="institutionDetail_back">
      <image :src='"/static/newImage/backIcons.png"' @click="leftClick" />
    </view>
    <view class="institutionDetail_num">
      <image :src='"/static/newImage/lbimgicon.png"' />
      {{ _$s(8, "t1-0", (currentNum)) + _$s(8, "t1-1", (institutionImage.length)) }}
    </view>
    <view class="institutionDetail_btbg" />
    <view class="institutionDetail_card">
      <view class="institutionDetail_cardTop">
        <view>
          <image :src='"/static/newImage/corwnIcon.png"' />
          <image :src='"/static/newImage/realizeIns.png"' />
          <view class="institutionDetail_cardFont" />
        </view>
        <image :src='"/static/newImage/instLevel.png"' @click="changeDetailShow(true, false)" />
      </view>
      <view class="institutionDetail_cardBottom">
        <view class="institutionDetail_cardBottomOne">{{ institutionDetails.institutionName }}</view>
        <view class="institutionDetail_cardBottomTwo">
          <view v-if="maxCer.length > 0">
            <view v-for="(e, n) in maxCer" :key="n" class="institutionDetail_level">{{ e }}</view>
          </view>
          <view>
            <view v-for="(e, n) in insitutionIntroduce.curriculumName" :key="n" class="institutionDetail_tag">{{ e }}</view>
          </view>
        </view>
        <view class="institutionDetail_cardBottomThree">
          <image :src='"/static/newImage/posbg.png"' />
          {{ insitutionIntroduce.fullName && insitutionIntroduce.fullName.length > 0 ? insitutionIntroduce.fullName[0] : "未知" }}
        </view>
        <view class="institutionDetail_cardBottomFour" @click="changeDetailShow(true, true)" />
      </view>
    </view>
  </view>
  <view v-if="awards_list.length > 0" class="institutionDetailawards">
    <view class="institutionDetailawardsTitle" />
    <view v-for="(e, r) in awards_list" :key="r" class="institutionDetailawardsItem">
      <image :src='"/static/newImage/awardsImg.png"' />
      <view class="institutionDetailawardsItemFont">{{ e }}</view>
    </view>
  </view>
  <view v-if="courseList.length > 0" class="institutionDetailcourse">
    <view class="institutionDetailcourse_title" />
    <view v-for="(e, n) in courseList" :key="e.id" class="institutionDetailcourse_item">
      <view class="institutionDetailcourse_itemTop">
        <text v-if="e.danceType" class="institutionDetailcourse_itemTag">{{ e.danceType ? e.danceType : "" }}</text>
        <text class="institutionDetailcourse_itemFont">{{ e.curriculumName }}</text>
      </view>
      <view class="institutionDetailcourse_itemMid">{{ e.chapter }}</view>
      <view class="institutionDetailcourse_itemBottom">{{ e.lecturer ? e.lecturer : "未知" }}</view>
    </view>
  </view>
  <view class="institutionDetailaddress">
    <view class="institutionDetailaddressTitle">
      <view />
      <image :src='"/static/newImage/boxbg.png"' @click="goHere()" />
    </view>
    <view class="institutionDetailaddressReal">
      <view class="institutionDetailaddressRealbg">
        <image :src='"/static/newImage/posbg.png"' />
      </view>
      {{ insitutionIntroduce.fullName && insitutionIntroduce.fullName.length > 0 ? insitutionIntroduce.fullName[0] : "未知" }}
    </view>
    <view class="institutionDetailmap">
      <map :longitude="longitude" :latitude="latitude" :markers="covers" />
    </view>
  </view>
  <view class="institutionDetailbtn">
    <image :src='"/static/newImage/phoneImg.png"' />
  </view>
  <view>
    <u-popup :show="popShow" round="10">
      <view v-if="isdetail" class="popShowClass">
        <view class="popShowTop">
          <view class="popShowTitle" />
          <image :src='"/static/img/project/close.png"' @click="changeDetailShow(false, true)" />
        </view>
        <view class="popShowBottom">
          <view class="popShowBottomItem">
            <view class="popShowBottomItemLeft" />
            <view class="popShowBottomItemRight">{{ (insitutionIntroduce.curriculumName && insitutionIntroduce.curriculumName.length > 0 ? insitutionIntroduce.curriculumName.join("、") : "暂无") }}</view>
          </view>
          <view class="popShowBottomItem">
            <view class="popShowBottomItemLeft" />
            <view class="popShowBottomItemRight">{{ (detailSpec()) }}</view>
          </view>
          <view class="popShowBottomItem">
            <view class="popShowBottomItemLeft" />
            <view class="popShowBottomItemRight">{{ insitutionIntroduce.fullName && insitutionIntroduce.fullName.length > 0 ? insitutionIntroduce.fullName[0] : "暂无" }}</view>
          </view>
          <view class="popShowBottomItem">
            <view class="popShowBottomItemLeft" />
            <view class="popShowBottomItemRight">{{ insitutionIntroduce.introduction ? insitutionIntroduce.introduction : "暂无" }}</view>
          </view>
        </view>
      </view>
      <view v-if="!isdetail" class="popShowLevel">
        <view class="popShowLevelTop">
          <view class="popShowTitle" />
          <image :src='"/static/img/project/close.png"' @click="changeDetailShow(false, false)" />
        </view>
        <view class="popShowLevelBottom">
          <view v-for="(e, r) in institutionCertified" :key="r" class="popShowLevelBottomItem">
            <view class="popShowLevelBottomTop" @click="changeLevelShow(e, r)">
              <view class="popShowLevelBottomItemLeft">
                <image :src='"/static/newImage/instIcon.png"' />
                <view class="popShowLevelBtItemLeftFont">{{ e.name }}</view>
              </view>
              <view class="popShowLevelBottomItemRight">
                <image v-if="!e.isChoose" :src='"/static/newImage/instlefticon.png"' />
                <image v-if="e.isChoose" :src='"/static/newImage/instBottomicon.png"' />
              </view>
            </view>
            <view v-if="e.isChoose" class="popShowLevelBottomBottom" @click="changeModelImg(true, e.img)">
              <image :src="e.img" />
            </view>
          </view>
        </view>
      </view>
    </u-popup>
  </view>
  <view>
    <u-popup :show="modelShow" mode="center" :overlayStyle="{ zIndex: 11e3 }" z-index="11100" @close='changeModelImg(false, "")'>
      <view>
        <image :src="currentImgSrc" />
      </view>
    </u-popup>
  </view>
</view>
</template>

<script>
/**
 * institution_detail-institution_detail —— 逻辑部分由 app-service.js 原始模块 410f 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("7ca3"));function a(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var i=Object.getOwnPropertySymbols(t);e&&(i=i.filter((function(e){return Object.getOwnPropertyDescriptor(t,e).enumerable}))),n.push.apply(n,i)}return n}function o(t){for(var e=1;e<arguments.length;e++){var n=null!=arguments[e]?arguments[e]:{};e%2?a(Object(n),!0).forEach((function(e){(0,r.default)(t,e,n[e])})):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):a(Object(n)).forEach((function(e){Object.defineProperty(t,e,Object.getOwnPropertyDescriptor(n,e))}))}return t}var s={data:function(){return{tarbarShow:!1,popShow:!1,currentNum:1,isShow:!0,insitutionIntroduce:{},institutionDetails:{},institutionImage:[],awards_list:[],courseList:[],currentImgSrc:"",longitude:0,latitude:0,isdetail:!0,covers:[],modelShow:!1,maxCer:[],institutionCertified:[]}},methods:{leftClick:function(){uni.navigateBack()},changeNum:function(t){this.currentNum=t.target.current+1},stopRoll:function(){},changeLevelShow:function(t,e){this.$set(this.institutionCertified,e,o(o({},this.institutionCertified[e]),{},{isChoose:!t.isChoose}))},changeModelImg:function(t,e){this.modelShow=t,this.currentImgSrc=e},changeDetailShow:function(t,e){var n=this;if(this.popShow=t,this.isdetail=e,t&&(this.isShow=!t),!t){var i=null;i=setTimeout((function(){n.isShow=!t,clearTimeout(i)}),300)}},detailSpec:function(){var t=[];return this.insitutionIntroduce.danceSpecie&&this.insitutionIntroduce.danceSpecie.map((function(e){t.push(e.danceName)})),0==t.length?"\u6682\u65e0":0!=t.length?t.join("\u3001"):void 0},cancelPrevent:function(){},goHere:function(){var t=this.insitutionIntroduce.position.split(","),e=parseFloat(t[1]),n=parseFloat(t[0]);uni.openLocation({latitude:e,longitude:n,success:function(){}})},getMapLocation:function(t){if(t.position){var e=t.position.split(",");this.longitude=parseFloat(e[0]),this.latitude=parseFloat(e[1]),this.covers.push({longitude:parseFloat(e[0]),latitude:parseFloat(e[1]),iconPath:"https://hellouniapp.dcloud.net.cn/static/location.png"})}},getDetail:function(t){var e=this;this.$api.institutionDetails({institutionId:t}).then((function(t){e.institutionDetails=t.data;var n=t.data.bannerList?t.data.bannerList:[];if(0==n.length){e.institutionImage=[{id:0,img:"../../static/newImage/detailbg.png"}]}else{var i=[];n.map((function(t,e){i.push({id:e,img:t})})),e.institutionImage=i}})),this.$api.findBriefIntroduction({institutionId:t}).then((function(t){200==t.code&&(e.insitutionIntroduce=t.data,e.getMapLocation(t.data))})),this.$api.findAwardsIntroduction({institutionId:t}).then((function(t){200==t.code&&t.data.map((function(t){e.awards_list.push(t)}))})),this.$api.findInstitutionCurriculum({institutionId:t}).then((function(t){200==t.code&&t.data.map((function(t){e.courseList.push(t)}))})),this.$api.getMaxCer({institutionId:t}).then((function(t){200==t.code&&(e.maxCer=t.data)})),this.$api.getInsCertified({institutionId:t}).then((function(t){if(200==t.code){var n=[];t.data.map((function(t){t.isChoose=!1,n.push(t)})),e.institutionCertified=n}}))}},onLoad:function(t){this.getDetail(t.institutionId)},onPageScroll:function(t){t.scrollTop<=0?this.tarbarShow=!1:this.tarbarShow=!0}};e.default=s}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "institution_detail-institution_detail"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 1999 */
.institutionDetailBox .institutionDetailbg .institutionDetail_card {width:702rpx;min-height:350rpx;background:#fff;border-radius:12rpx;position:absolute;box-sizing:border-box;top:546rpx;left:24rpx}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardTop {height:88rpx;display:flex;align-items:center;justify-content:space-between;padding-left:26rpx;box-sizing:border-box;background-image:url();background-repeat:no-repeat;background-size:100% 100%}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardTop .institutionDetail_cardFont {font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(77,85,139,.65);line-height:88rpx}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom {width:100%;min-height:262rpx;padding:24rpx;overflow:hidden;box-sizing:border-box;background-color:#fff}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom .institutionDetail_cardBottomOne {width:100%;font-size:32rpx;font-family:PingFangSC-Semibold,PingFang SC;font-weight:600;color:rgba(0,0,0,.85);line-height:44rpx;margin-bottom:12rpx;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom .institutionDetail_cardBottomTwo {margin-bottom:24rpx}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom .institutionDetail_cardBottomTwo .institutionDetail_level {flex-shrink:0;width:23%;height:38rpx;background:linear-gradient(256deg,#fff6ec,#f1c0a6);-webkit-backdrop-filter:blur(100rpx);backdrop-filter:blur(100rpx);border-radius:0rpx 14rpx 0rpx 14rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#a6551e;line-height:38rpx;margin-right:8rpx;margin-bottom:4rpx;text-align:center}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom .institutionDetail_cardBottomTwo .institutionDetail_tag {flex-shrink:0;padding:8rpx;box-sizing:border-box;height:36rpx;background:#f7f7fb;border-radius:2rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777;margin-right:8rpx;display:flex;align-items:center}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom .institutionDetail_cardBottomThree {width:100%;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#626b80;line-height:32rpx;margin-bottom:36rpx;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.institutionDetailBox .institutionDetailbg .institutionDetail_card .institutionDetail_cardBottom .institutionDetail_cardBottomFour {font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#4d558b;line-height:34rpx;text-align:center}
.institutionDetailBox .institutionDetailawards {width:702rpx;background:#fff;border-radius:12rpx;margin:0 auto;margin-bottom:24rpx;padding:24rpx;box-sizing:border-box}
.institutionDetailBox .institutionDetailawards .institutionDetailawardsTitle {font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:44rpx;margin-bottom:24rpx}
.institutionDetailBox .institutionDetailawards .institutionDetailawardsItem {width:100%;margin-bottom:24rpx;display:flex;align-items:center}
.institutionDetailBox .institutionDetailawards .institutionDetailawardsItem .institutionDetailawardsItemFont {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#1a1a1a;line-height:40rpx}
.institutionDetailBox .institutionDetailcourse {width:702rpx;background:#fff;border-radius:12rpx;padding:24rpx;box-sizing:border-box;margin:0 auto;margin-bottom:24rpx}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_title {font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:44rpx;margin-bottom:24rpx}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_item {width:100%;border-bottom:1px solid #f4f4f4;margin-bottom:24rpx;padding-bottom:26rpx}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_item .institutionDetailcourse_itemTop {margin-bottom:16rpx}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_item .institutionDetailcourse_itemTop .institutionDetailcourse_itemTag {min-width:76rpx;display:inline-block;height:36rpx;padding:8rpx;text-align:center;box-sizing:border-box;background:linear-gradient(290deg,rgba(255,178,125,.2),rgba(236,139,71,.2));border-radius:4rpx;margin-right:16rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#70320e}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_item .institutionDetailcourse_itemTop .institutionDetailcourse_itemFont {height:36rpx;font-size:28rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);line-height:36rpx}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_item .institutionDetailcourse_itemMid {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:34rpx;margin-bottom:8rpx}
.institutionDetailBox .institutionDetailcourse .institutionDetailcourse_item .institutionDetailcourse_itemBottom {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:34rpx}
.institutionDetailBox .institutionDetailaddress {width:702rpx;padding:24rpx;box-sizing:border-box;background:#fff;margin:0 auto;border-radius:12rpx;margin-bottom:56rpx}
.institutionDetailBox .institutionDetailaddress .institutionDetailaddressTitle {display:flex;align-items:center;justify-content:space-between;font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:44rpx;margin-bottom:18rpx}
.institutionDetailBox .institutionDetailaddress .institutionDetailaddressReal {font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#626b80;line-height:32rpx;display:flex;align-items:center;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#626b80;line-height:32rpx;margin-bottom:12rpx}
.institutionDetailBox .institutionDetailaddress .institutionDetailaddressReal .institutionDetailaddressRealbg {width:32rpx;height:32rpx;border:1rpx solid #fff;margin-right:8rpx;display:flex;align-items:center;justify-content:center;margin-bottom:12rpx}
.institutionDetailBox .institutionDetailaddress .institutionDetailmap {width:652rpx;height:236rpx;border-radius:12rpx;overflow:hidden}
.institutionDetailBox .institutionDetailbtn {width:702rpx;height:96rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#fff;margin:0 auto;display:flex;align-items:center;justify-content:center}
.institutionDetailBox .popShowClass {width:100%;height:802rpx;border-radius:25rpx}
.institutionDetailBox .popShowClass .popShowTop {width:100%;box-sizing:border-box;height:112rpx;display:flex;align-items:center;justify-content:space-between;padding:0rpx 24rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%}
.institutionDetailBox .popShowClass .popShowTop .popShowTitle {font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:32rpx}
.institutionDetailBox .popShowClass .popShowBottom {height:662rpx;padding:48rpx 26rpx;box-sizing:border-box;background-color:#fff}
.institutionDetailBox .popShowClass .popShowBottom .popShowBottomItem {width:100%;margin-bottom:20rpx;padding-left:32rpx;box-sizing:border-box;background:#fff;display:flex;justify-content:space-between;align-items:flex-start}
.institutionDetailBox .popShowClass .popShowBottom .popShowBottomItem .popShowBottomItemLeft {font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#777}
.institutionDetailBox .popShowClass .popShowBottom .popShowBottomItem .popShowBottomItemRight {width:500rpx;overflow:scroll;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#1a1a1a}
.institutionDetailBox .popShowLevel {width:100%;height:802rpx;border-radius:25rpx;background-color:#f2f4f7}
.institutionDetailBox .popShowLevel .popShowLevelTop {width:100%;box-sizing:border-box;height:112rpx;display:flex;margin-bottom:48rpx;align-items:center;justify-content:space-between;padding:0rpx 24rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%}
.institutionDetailBox .popShowLevel .popShowLevelTop .popShowTitle {font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:32rpx}
.institutionDetailBox .popShowLevel .popShowLevelBottom {height:590rpx;overflow:scroll;padding:0rpx 26rpx;box-sizing:border-box;background-color:#f2f4f7}
.institutionDetailBox .popShowLevel .popShowLevelBottom .popShowLevelBottomItem {width:706rpx;background:#fff;box-sizing:border-box;border-radius:12rpx;margin-bottom:16rpx}
.institutionDetailBox .popShowLevel .popShowLevelBottom .popShowLevelBottomItem .popShowLevelBottomTop {display:flex;align-items:center;justify-content:space-between;padding:28rpx 36rpx;height:112rpx;box-sizing:border-box}
.institutionDetailBox .popShowLevel .popShowLevelBottom .popShowLevelBottomItem .popShowLevelBottomTop .popShowLevelBottomItemLeft {display:flex;align-items:center;height:42rpx}
.institutionDetailBox .popShowLevel .popShowLevelBottom .popShowLevelBottomItem .popShowLevelBottomTop .popShowLevelBottomItemLeft .popShowLevelBtItemLeftFont {font-size:32rpx;font-family:PingFangSC,PingFang SC;font-weight:400;color:#1a1a1a}
.institutionDetailBox .popShowLevel .popShowLevelBottom .popShowLevelBottomItem .popShowLevelBottomTop .popShowLevelBottomItemRight {width:42rpx;height:42rpx}
.institutionDetailBox .popShowLevel .popShowLevelBottom .popShowLevelBottomItem .popShowLevelBottomBottom {width:706rpx;padding:32rpx 32rpx;box-sizing:border-box;display:flex;align-items:center;justify-content:center}
</style>
