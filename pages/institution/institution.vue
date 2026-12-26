<template>
<view class="instTotalBox">
  <view class="instfTopbox" :style='{ marginBottom: topShow ? mrbH + "rpx" : "16rpx", height: topShow ? 2 * statusheight + 400 + "rpx" : 2 * statusheight + 258 + "rpx" }' />
  <view class="instTopbox" :style='{ height: topShow ? 2 * statusheight + 400 + "rpx" : 2 * statusheight + 258 + "rpx" }'>
    <u-navbar :placeholder="true" :autoBack="true" bgColor="unset" @leftClick="leftClick">
      <view class="instTopBoxCenter">
        <view class="instTopBoxCenterTotal" :class='0 == acitveIndex ? "instTopBoxCenterActive" : ""' :style='{ color: isLoading ? "gray" : "", opacity: isLoading ? "0.4" : "" }' @click="changeActiveIndex(0)">
          <view v-if="0 == acitveIndex" class="instTopBoxCenterAcBlock" />
        </view>
        <view class="instTopBoxCenterRec" :class='1 == acitveIndex ? "instTopBoxCenterActive" : ""' :style='{ color: isLoading ? "gray" : "", opacity: isLoading ? "0.4" : "" }' @click="changeActiveIndex(1)">
          <view v-if="1 == acitveIndex" class="instTopBoxCenterAcBlock" />
        </view>
      </view>
    </u-navbar>
    <u-input v-if="topShow" placeholder="输入机构名称" border="surround" prefixIcon="search" prefixIconStyle="font-size:1.3rem;color:#979797" @confirm="SearchQuery" @change="change">
      <template>
        <view>
          <view class="instreset" @click="SearchQuery" />
          <view class="instreset" @click="resetAllQuery" />
        </view>
      </template>
    </u-input>
    <view v-if="topShow" class="instmap">
      <view v-if="mapFshow">
        <map v-if="mapShow" :class="specClass" :longitude="longitude" :latitude="latitude" :markers="covers">
          <cover-image :src='"/static/newImage/boxbg.png"' @click="goHere(1)" />
        </map>
      </view>
      <swiper v-if="recommandInst && 0 != recommandInst.length && mapFshow" class="swiper" :indicator-dots="indicatorDots" :autoplay="autoplay" :interval="interval" :duration="duration" @change="swiperChange">
        <swiper-item v-for="(e, n) in recommandInst" :key="e.id" class="swiperBox" @click="goDetail(e.id)">
          <view class="swiperBoxLeft">
            <image :src='e.logo ? e.logo : "../../static/newImage/nohaveData.png"' />
          </view>
          <view class="swiperBoxRight">
            <view class="swiperBoxRightName">{{ e.institutionName }}</view>
            <view v-if="e.maxCer && e.maxCer.length > 0">
              <view v-for="(e2, n2) in e.maxCer" :key="n2" class="swiperinstListMaxCertItem">{{ e2 }}</view>
            </view>
            <view class="swiperBoxRightAddress">{{ e.introduction ? e.introduction : "暂无" }}</view>
            <view class="swiperBoxRightDistance">
              <text>{{ distance ? distance : "未知" }}</text>
            </view>
          </view>
        </swiper-item>
      </swiper>
      <view v-if="recommandInst && 0 == recommandInst.length">
        <view>
          <image :src='"/static/img/common/zu_kong.png"' />
          <view />
        </view>
      </view>
    </view>
    <view class="instChooseBoxT" :style='{ paddingTop: topShow ? "32rpx" : "0", backgroundColor: topShow ? "#F2F4F7" : "" }'>
      <view class="instAllFont" />
      <view class="instChoose">
        <view class="instLeftChoose" @click="changeAreaShow(true)">
          {{ currentCityText }}
          <u-icon size="10" name="arrow-down-fill" />
        </view>
        <view class="instRightChoose" @click="changeLevelShow(true)">
          {{ currentLevelText }}
          <u-icon size="10" name="arrow-down-fill" />
        </view>
        <u-picker :show="areaShow" :columns="cityList" keyName="label" @change="changeHandler" @confirm="confirmArea" @cancel="changeAreaShow(false)" />
        <u-picker :show="levelShow" :columns="levelList" keyName="label" @change="changeLevelHandler" @confirm="confirmLevel" @cancel="changeLevelShow(false)" />
      </view>
    </view>
  </view>
  <view class="instBottombox" @touchmove="e.stopPropagation(), handletouchstart(e)" @touchend="handletouchend">
    <view v-if="instList && instList.length > 0">
      <view v-for="(e, n) in instList" :key="e.id" class="instList" @click="goDetail(e.id)">
        <view class="instListTop">
          <image :src='e.logo ? e.logo : "../../static/newImage/nohaveData.png"' />
          <view class="instListRight">
            <view class="instListName">{{ e.institutionName }}</view>
            <view v-if="e.maxCer && e.maxCer.length > 0" class="instListMaxCert">
              <view v-for="(e2, n2) in e.maxCer" :key="n2" class="instListMaxCertItem">{{ e2 }}</view>
            </view>
            <view class="instListAddress">{{ e.introduction ? e.introduction : "暂无" }}</view>
          </view>
        </view>
        <view v-if="0 != e.curriculumName.length" class="instListMid" :style='e.showtrue ? {} : e.curriculumName.length > 1 ? { height: "118rpx" } : { height: "68rpx" }'>
          <view v-for="(n2, r) in e.curriculumName" :key="r" class="instListMidInfo" :style='{ marginBottom: r == e.curriculumName.length - 1 ? 0 : "16rpx" }'>
            <view class="instListMidInfoLeft" />
            <view class="instListMidInfoRight">{{ n2 }}</view>
          </view>
        </view>
        <view v-if="e.curriculumName.length > 2" class="instListBottom" :style="e.showtrue ? { backgroundImage: &quot;url('../../static/newImage/uparrow.png')&quot; } : { backgroundImage: &quot;url('../../static/newImage/downarrow.png')&quot; }" @click="n.stopPropagation(), changeHeight(e)" />
      </view>
    </view>
    <view v-if="instList && 0 == instList.length && !isLoading">
      <u-empty mode="data" icon="../../static/img/common/zu_kong.png" />
    </view>
    <view>{{ isLoading || total != instList.length ? "正在加载中...." : "已经到底啦~" }}</view>
  </view>
</view>
</template>

<script>
/**
 * institution-institution —— 逻辑部分由 app-service.js 原始模块 230d 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("127e")),a=i(n("ee10")),o={data:function(){return{inputvalue:"",longitude:0,distance:0,latitude:0,acitveIndex:0,topShow:!0,indicatorDots:!0,autoplay:!1,interval:2e3,duration:500,currentPostion:[],mapShow:!0,mapFshow:!0,currentSwiperIndex:0,queryString:"\u5168\u90e8",covers:[],selectvalue:0,statusheight:"",currentPage:1,total:0,isLoading:!0,pageSize:10,mrbH:600,specClass:"Mapshow",posTionList:[],instList:[],recommandInst:[],cityList:[],cityListData:[],initCityListData:[],cityListDataF:[],currentCity:"",currentCityText:"\u5730\u533a",currentLevelText:"\u8d44\u8d28\u7b49\u7ea7",currentLevel:"",levelList:[],areaShow:!1,levelShow:!1}},onPageScroll:function(t){if(t.scrollTop<=150)this.areaShow||this.levelShow||(this.mapShow=!0),this.mapFshow=!0,this.mrbH=600;else{if(this.instList.length<6)return;this.mapShow=!1,this.mapFshow=!1,this.mrbH=265}},onReachBottom:function(){this.total!=this.instList.length&&(""==this.inputvalue&&"\u8d44\u8d28\u7b49\u7ea7"==this.currentLevelText&&"\u5730\u533a"==this.currentCityText?this.getList():this.getSearchList())},methods:{getHeight:function(){var t=this;uni.getSystemInfo({success:function(e){t.statusheight=e.statusBarHeight}})},leftClick:function(){uni.navigateTo({url:"/pages/home/index"})},changeActiveIndex:function(t){this.isLoading||(this.acitveIndex=t,0==t&&(this.topShow=!0,this.inputvalue="",this.currentCity="",this.currentCityText="\u5730\u533a",this.currentLevelText="\u8d44\u8d28\u7b49\u7ea7",this.currentLevel="",this.queryString="\u5168\u90e8",this.resetQuery(),this.getList()),1==t&&(this.topShow=!1,this.inputvalue="",this.currentCity="",this.currentCityText="\u5730\u533a",this.currentLevelText="\u8d44\u8d28\u7b49\u7ea7",this.currentLevel="",this.queryString="\u63a8\u8350",this.recommandInst=[],this.resetQuery(),this.getList(),this.getRecList()))},change:function(t){this.inputvalue=t,""==t&&(this.resetQuery(),"\u5730\u533a"==this.currentCityText&&"\u8d44\u8d28\u7b49\u7ea7"==this.currentLevelText?this.getList():this.getSearchList())},swiperChange:function(t){this.distance=0,this.currentSwiperIndex=t.target.current,this.getMapLocation(this.recommandInst[t.target.current],!1)},swiperClick:function(){},selectChange:function(){},goHere:function(t){uni.openLocation({latitude:this.latitude,longitude:this.longitude,success:function(){}})},handletouchstart:function(){},handletouchend:function(){},goDetail:function(t){uni.navigateTo({url:"/pages/institution_detail/institution_detail?institutionId=".concat(t)})},changeHeight:function(t){var e=this;this.instList.map((function(n,i){t.id==n.id&&e.$set(e.instList[i],"showtrue",!t.showtrue)}))},getList:function(){var t=this;this.isLoading=!0;var e={currentPage:this.currentPage,pageSize:this.pageSize};this.topShow||(e.recommend=!0),this.$api.searchInstitution(e).then((function(e){t.isLoading=!1,200==e.code&&(t.total=e.data.total,t.currentPage=t.currentPage+1,e.data.data.map((function(e){e.showtrue=!1,t.instList.push(e)})))}))},getRecList:function(){var t=this,e=this;this.$api.searchInstitution({currentPage:this.currentPage,pageSize:10,recommend:!0}).then((function(n){200==n.code&&n.data.data.map(function(){var n=(0,a.default)(r.default.mark((function n(i,a){var o;return r.default.wrap((function(n){while(1)switch(n.prev=n.next){case 0:if(t.recommandInst.push(i),0!=a){n.next=6;break}return n.next=4,t.$store.dispatch("requestPermissions","ACCESS_FINE_LOCATION");case 4:o=n.sent,1!==o||uni.getLocation({isHighAccuracy:!0,type:"wgs84",success:function(t){var n={longitude:0,latitude:0};n.longitude=t.longitude,n.latitude=t.latitude,e.currentPostion.push(n),e.getMapLocation(i,!0)}});case 6:case"end":return n.stop()}}),n)})));return function(t,e){return n.apply(this,arguments)}}())}))},getSearchList:function(){var t=this;this.isLoading=!0;var e={currentPage:this.currentPage,pageSize:this.pageSize};this.topShow||(e.recommend=!0),""!=this.inputvalue&&(e.queryName=this.inputvalue),"\u5730\u533a"!=this.currentCityText&&(e.city=this.currentCity),"\u8d44\u8d28\u7b49\u7ea7"!=this.currentLevelText&&(e.level=this.currentLevel),this.$api.searchInstitution(e).then((function(e){t.isLoading=!1,200==e.code&&(t.total=e.data.total,t.currentPage=t.currentPage+1,e.data.data.map((function(e){t.instList.push(e)})))}))},getArea:function(){var t=this;this.$api.getProvince().then((function(e){var n=[];200==e.code&&(e.data.map((function(e,i){0==i&&t.$api.getCity({provinceId:e.number}).then((function(e){200==e.code&&e.data.map((function(e,n){0==n&&(t.cityListData.push("\u5730\u533a"),t.cityListDataF.push({id:-1,label:"\u5730\u533a"}),t.$refs.uPicker.setColumnValues(1,t.cityListData))}))})),n.push({label:e.label,id:e.number})})),n.unshift({label:"\u5168\u90e8\u5730\u533a",id:-1}),t.cityList.push(n))}))},changeHandler:function(t){var e=this,n=t.columnIndex,i=(t.value,t.values),r=t.index,a=t.picker,o=void 0===a?this.$refs.uPicker:a;0===n&&(this.cityListData=[],-1==i[0][r].id?(this.cityListData.push("\u5730\u533a"),this.cityListDataF.push({id:-1,label:"\u5730\u533a"})):this.$api.getCity({provinceId:i[0][r].id}).then((function(t){200==t.code&&t.data.map((function(t){e.cityListData.push(t.label),e.cityListDataF.push({id:t.number,label:t.label})}))})),o.setColumnValues(1,this.cityListData))},resetAllQuery:function(){this.inputvalue="",this.currentCity="",this.currentCityText="\u5730\u533a",this.currentLevelText="\u8d44\u8d28\u7b49\u7ea7",this.currentLevel="",this.queryString="\u5168\u90e8",this.resetQuery(),this.getList()},SearchQuery:function(){this.resetQuery(),""==this.inputvalue&&"\u5730\u533a"==this.currentCityText&&"\u8d44\u8d28\u7b49\u7ea7"==this.currentLevelText?this.getList():this.getSearchList()},getLevel:function(){var t=this;this.$api.getInsLevel().then((function(e){var n=[],i=[];200==e.code&&(e.data.map((function(t){t="\u627f\u529e\u5355\u4f4d\u8d44\u8d28\u7b49\u7ea7-"+t,i.push(t)})),i.unshift("\u5168\u90e8"),n.push(i),t.levelList=n)}))},resetQuery:function(){this.currentPage=1,this.total=0,this.instList=[]},changeAreaShow:function(t){this.areaShow=t,this.mapShow=!t},changeLevelShow:function(t){this.levelShow=t,this.mapShow=!t},confirmArea:function(t){var e=this;this.mapShow=!0,this.cityListDataF.map((function(n){t.value[1]==n.label&&(e.currentCity=n.id,e.currentCityText=n.label,e.areaShow=!1)})),this.resetQuery(),this.getSearchList()},changeLevelHandler:function(t){},confirmLevel:function(t){this.mapShow=!0,"\u5168\u90e8"==t.value[0]?(this.currentLevel="",this.currentLevelText="\u8d44\u8d28\u7b49\u7ea7"):(this.currentLevel=t.value[0].split("\u627f\u529e\u5355\u4f4d\u8d44\u8d28\u7b49\u7ea7-")[1],this.currentLevelText=t.value[0]),this.levelShow=!1,this.resetQuery(),this.getSearchList()},getMapLocation:function(t,e){var n=this;if(t.position){this.covers=[];var i=t.position.split(",");n.longitude=parseFloat(i[0]),n.latitude=parseFloat(i[1]),n.covers.push({longitude:parseFloat(i[0]),latitude:parseFloat(i[1]),iconPath:"https://hellouniapp.dcloud.net.cn/static/location.png"}),uni.request({url:"https://restapi.amap.com/v3/distance?origins=".concat(n.currentPostion[0].longitude,",").concat(n.currentPostion[0].latitude,"&destination=").concat(parseFloat(i[0]),",").concat(parseFloat(i[1]),"&key=66d834833e08726197caf5ec29003c14"),method:"GET",success:function(t){1==t.data.status&&(n.distance=t.data.results[0].distance/1e3)}})}}},onLoad:function(){this.getRecList(),this.getList(),this.getArea(),this.getLevel()},onShow:function(){this.getHeight()}};e.default=o}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "institution-institution"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 e1bf */
.instTotalBox .instTopBoxCenter {width:300rpx;height:53rpx;display:flex;align-items:center;justify-content:center;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#1a1a1a}
.instTotalBox .instTopBoxCenter .instTopBoxCenterTotal {width:72rpx;height:36rpx;margin-right:48rpx;text-align:center;line-height:36rpx}
.instTotalBox .instTopBoxCenter .instTopBoxCenterRec {width:72rpx;height:36rpx;text-align:center;line-height:36rpx}
.instTotalBox .instTopBoxCenter .instTopBoxCenterActive {font-size:36rpx;font-family:PingFangSC-Semibold,PingFang SC;font-weight:600;color:#1a1a1a;line-height:36rpx}
.instTotalBox .instTopBoxCenter .instTopBoxCenterAcBlock {width:32rpx;height:6rpx;background:#f4528a;border-radius:200rpx;margin:0 auto;margin-top:8rpx}
.Mapshow {width:100%;height:324rpx;border-radius:12rpx;position:relative}
.instmap {width:702rpx;margin:0 auto;z-index:999;position:relative}
.instmap .uni-swiper-dot {width:10rpx;height:10rpx;background:#cbcbcb;border-radius:5rpx}
.instmap .uni-swiper-dot-active {width:40rpx;height:10rpx;background:#f4528a;border-radius:5rpx}
.instmap .swiperBox {width:702rpx;height:254rpx;background:#fff;box-shadow:0rpx 8rpx 8rpx 0rpx rgba(72,128,245,0);border-radius:0rpx 0rpx 12rpx 12rpx;padding:24rpx;padding-top:32rpx;display:flex;box-sizing:border-box}
.instmap .swiperBox .swiperBoxLeft {width:160rpx;height:160rpx;margin-right:32rpx}
.instmap .swiperBox .swiperBoxLeft img {width:160rpx;height:160rpx;border-radius:15rpx}
.instmap .swiperBox .swiperBoxRight .swiperinstListMaxCertItem {flex-shrink:0;width:156rpx;height:38rpx;background:linear-gradient(256deg,#fff6ec,#f1c0a6);-webkit-backdrop-filter:blur(100rpx);backdrop-filter:blur(100rpx);border-radius:0rpx 14rpx 0rpx 14rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#a6551e;line-height:38rpx;margin-right:8rpx;text-align:center}
.instmap .swiperBox .swiperBoxRight .swiperBoxRightDistance {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:36rpx;margin-bottom:8rpx}
.instmap .swiperBox .swiperBoxRight .swiperBoxRightName {width:480rpx;font-size:28rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:40rpx;margin-bottom:6rpx;text-overflow:ellipsis;overflow:hidden;word-break:break-all;white-space:nowrap}
.instmap .swiperBox .swiperBoxRight .swiperBoxRightAddress {width:480rpx;font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#626b80;line-height:32rpx;margin-bottom:6rpx;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.instmap .swiperBox .swiperBoxRight .swiperBoxRightLevel {background-image:url();background-size:100% 100%;background-repeat:no-repeat;min-width:170rpx;height:36rpx;padding:6rpx 8rpx;font-size:20rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#f4528a;line-height:36rpx;margin-right:6rpx}
.instmap .instListGoHere {position:absolute;top:50%;right:0;-webkit-transform:translateY(-50%);transform:translateY(-50%);border-radius:24rpx;background-image:url();background-size:100% 100%;background-repeat:no-repeat;z-index:1000000;padding:16rpx 20rpx;width:100rpx;height:100rpx}
.instmap .instListGoHere .instListGoHereArrow {width:32rpx;height:32rpx;background-image:url();background-size:100% 100%;background-repeat:no-repeat;margin:0 auto;margin-bottom:8rpx}
.instmap .instListGoHere .instListGoHereFont {font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#fff;line-height:28rpx;text-align:center}
.instTopbox {background-image:url();width:750rpx;background-repeat:no-repeat;background-size:100% 100%;position:fixed;top:0;z-index:9999}
.instTopbox .instChooseBoxT {width:100%;height:174rpx;padding:0rpx 24rpx;box-sizing:border-box}
.instTopbox .instChooseBoxT .instAllFont {width:128rpx;height:44rpx;font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:44rpx;margin-bottom:16rpx}
.instTopbox .instChooseBoxT .instChoose {width:100%;display:flex;justify-content:space-between;font-size:28rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#1a1a1a;margin-bottom:16rpx}
.instTopbox .instChooseBoxT .instChoose .instLeftChoose {width:343rpx;height:82rpx;background:#fff;border-radius:8rpx;display:flex;align-items:center;justify-content:center;margin-right:8rpx}
.instTopbox .instChooseBoxT .instChoose .instRightChoose {width:343rpx;height:82rpx;background:#fff;border-radius:8rpx;display:flex;align-items:center;justify-content:center}
.instfTopbox {width:750rpx}
.instBottombox {width:750rpx;box-sizing:border-box;padding:0rpx 24rpx}
.instBottombox .instList {width:702rpx;background:#fff;border-radius:12rpx;margin-bottom:16rpx;padding:24rpx;box-sizing:border-box}
.instBottombox .instList .instListTop {width:100%;min-height:150rpx;box-sizing:border-box;border-radius:12rpx;margin-bottom:16rpx;display:flex;align-items:center}
.instBottombox .instList .instListTop .instListRight {width:460rpx}
.instBottombox .instList .instListTop .instListRight .instListName {font-size:32rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#1a1a1a;line-height:44rpx;margin-bottom:4rpx;text-overflow:ellipsis;overflow:hidden;word-break:break-all;white-space:nowrap}
.instBottombox .instList .instListTop .instListRight .instListLevel {display:inline-block;box-sizing:border-box;text-align:center;height:36rpx;padding:6rpx 8rpx;font-size:20rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:#f4528a;background-image:url();background-size:100% 100%;background-repeat:no-repeat;margin-right:10rpx;margin-bottom:4rpx}
.instBottombox .instList .instListTop .instListRight .instListMaxCert .instListMaxCertItem {flex-shrink:0;width:156rpx;height:38rpx;background:linear-gradient(256deg,#fff6ec,#f1c0a6);-webkit-backdrop-filter:blur(100rpx);backdrop-filter:blur(100rpx);border-radius:0rpx 14rpx 0rpx 14rpx;font-size:20rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:#a6551e;line-height:38rpx;margin-right:8rpx;text-align:center}
.instBottombox .instList .instListTop .instListRight .instListAddress {font-size:24rpx;font-family:PingFangSC-Regular,PingFang SC;font-weight:400;color:rgba(0,0,0,.45);line-height:34rpx;margin-bottom:4rpx;overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.instBottombox .instList .instListMid {width:654rpx;background:#f2f5fa;border-radius:8rpx;margin-bottom:16rpx;padding:18rpx 16rpx;box-sizing:border-box;overflow:hidden}
.instBottombox .instList .instListMid .instListMidInfo {height:34rpx;display:flex;align-items:center}
.instBottombox .instList .instListMid .instListMidInfo .instListMidInfoLeft {margin-right:12rpx;background-image:url();background-repeat:no-repeat;background-size:100% 100%;width:32rpx;height:32rpx}
.instBottombox .instList .instListMid .instListMidInfo .instListMidInfoRight {width:578rpx;font-size:24rpx;font-family:PingFangSC-Medium,PingFang SC;font-weight:500;color:rgba(0,0,0,.85);line-height:34rpx;text-overflow:ellipsis;white-space:nowrap;overflow:hidden}
.instBottombox .instList .instListBottom {width:24rpx;height:24rpx;background-size:100% 100%;background-repeat:no-repeat;margin:0 auto}
</style>
