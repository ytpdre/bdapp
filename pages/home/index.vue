<template>
<view class="page" @scroll="lower(10)">
  <view class="dance_header" :style='"padding-top:" + height + "px"' />
  <view :style='"padding-top:" + height + "px"' />
  <view class="dance_homeTop">
    <view class="dance_homeIcon">
      <view v-for="(e, n) in tags" :key="n" class="dance_homeIconItem" @click="toWebView(e.path, e.is_login)">
        <image class="dance_homeIconItemImg" :src="e.img" />
        <view class="dance_homeIconItemFont">{{ e.text }}</view>
      </view>
    </view>
    <view class="dance_homeSwiperBox">
      <swiper v-if="!bannerIsLoading" class="dance_homeSwiper">
        <swiper-item v-for="(e, n) in thumbnail" :key="n" class="dance_homeSwiperItem" @click='toWebView(e.gotrans ? e.needParams ? e.path + "/" + e.id : "/danceEvaluation" : "/bannerDetail/" + e.id)'>
          <image class="dance_homeSwiperItemImg" :src="e.thumbnail" />
        </swiper-item>
      </swiper>
      <view v-if="bannerIsLoading">
        <u-skeleton avatarShape="square" rows="3" :title="false" :loading="true" />
      </view>
    </view>
  </view>
  <view class="dance_homeTalk">
    <view class="dance_homeTalkTitle">
      <view class="dance_homeTalkTitleLeft" />
      <view class="dance_homeTalkTitleRight" @click='toWebView("/homeNewsCenter/1")'>
        <image class="dance_homeTalkTitleArrow" :src='"/static/newImage/littleArrow.png"' />
      </view>
    </view>
    <u-skeleton rows="2" :title="false" :loading="talkIsLoading">
      <swiper class="dance_homeTalkSwiper">
        <swiper-item v-for="(e, n) in notice" :key="n" class="dance_homeTalkSwiperItem">
          <view v-for="(e2, n2) in e" :key="e2.id" class="dance_homeTalkItem" @click='toWebView("/homeNewsDetail/" + e2.noticeMessageId)'>
            <view class="dance_homeTalkItemLeft">
              <view class="dance_homeTalkItemSign">{{ e2.noticeType ? e2.noticeType : "通告" }}</view>
              <view class="dance_homeTalkItemInfo">{{ e2.publishTitle }}</view>
            </view>
            <view class="dance_homeTalkItemRight">{{ (detailDate(e2.publishDate)) }}</view>
          </view>
        </swiper-item>
      </swiper>
    </u-skeleton>
  </view>
  <view class="dance_teacherRecommand">
    <view class="dance_teacherRemdTop">
      <view class="dance_teacherRemdTopLeft">
        <view class="dance_teacherRemdTLFont" />
        <view class="dance_teacherRemdTLImgBox">
          <image class="dance_teacherRemdTLImg" :src='"/static/newImage/hotfire.png"' />
        </view>
        <view class="dance_teacherRemdTLHot" />
      </view>
      <view class="dance_teacherRemdTopRight" @click='toWebView("/teacher")'>
        <image :src='"/static/newImage/littleArrow.png"' />
      </view>
    </view>
    <view class="dance_teacherRemdMid">
      <swiper v-if="teacher && teacher.length > 0" class="dance_swiper">
        <swiper-item v-for="(e, n) in teacher" :key="n" class="dance_swiperItem">
          <view class="dance_siwperItemBox">
            <view class="dance_swiperItemName">
              <view class="dance_swiperItemOne">{{ e.nickname ? e.nickname : e.name }}</view>
              <view v-if='"" != e.label'>
                <view v-for='(e2, n2) in e.label.split(",")' :key="n2" class="dance_swiperItemTwo">{{ e2 }}</view>
              </view>
              <view class="dance_swiperItemFour">
                <image :src="e.headAvatar" />
              </view>
            </view>
            <view class="dance_swiperItemZzInfo">{{ _$s("46-" + a, "t0-0", (e.university ? "毕业于" + e.university : "")) + _$s("46-" + a, "t0-1", (e.university && e.awards.length > 0 ? "," : "")) + _$s("46-" + a, "t0-2", (e.awards && e.awards.length > 0 ? "曾获得" + e.awards[0] + "等奖项" : "")) + _$s("46-" + a, "t0-3", (!e.university && e.awards && 0 == e.awards.length ? "暂无" : "")) }}</view>
            <view class="dance_swiperItemInfo">{{ e.introduction ? e.introduction : "暂无" }}</view>
            <view class="dance_swiperItemBtnBox">
              <view class="dance_swiperItemBtn" @click='toWebView("/homeTeacherDetail/" + e.id)' />
            </view>
          </view>
        </swiper-item>
      </swiper>
      <view v-if="teacher && 0 == teacher.length">
        <u-skeleton :avatar="true" avatarShape="square" avatar-size="50" rows="3" :title="true" :loading="teacherIsLoading">
          <u-empty mode="data" icon="../../static/img/common/zu_kong.png" />
        </u-skeleton>
      </view>
    </view>
  </view>
  <view class="dance_videoRecommand">
    <view class="dance_videoTop">
      <view class="dance_videoTitleBox">
        <view class="dance_videoTitle" />
        <view class="dance_videoInfo" />
      </view>
      <view class="dance_videoTotal" @click='toWebView("/videoList")'>
        <image :src='"/static/newImage/littleArrow.png"' />
      </view>
    </view>
    <view class="dance_videoBottom">
      <swiper v-if="videoList && videoList.length > 0" class="video_swiper">
        <swiper-item v-for="(e, r) in videoList" :key="r" class="video_swiperItem">
          <view class="video_ImageBox" @click='toWebView("/videoListClass&tag=" + e.videoTitle + "&title=" + e.fileName + "&likeNum=" + (e.likeNum ? e.likeNum : 0) + "&url=" + e.fileUrl)'>
            <image :src="e.videoJpg" />
            <image class="video_bfIcon" :src='"/static/newImage/videobficon.png"' />
            <view class="video_tag">{{ e.videoTitle }}</view>
            <image class="video_new" :src='"/static/newImage/newImg.png"' />
          </view>
          <view class="video_title">{{ e.fileName ? e.fileName : "暂无" }}</view>
        </swiper-item>
      </swiper>
      <view v-if="videoList && 0 == videoList.length">
        <u-skeleton :avatar="true" avatarShape="square" avatar-size="50" rows="4" :title="true" :loading="videoIsLoading">
          <u-empty mode="data" icon="../../static/img/common/zu_kong.png" />
        </u-skeleton>
      </view>
    </view>
  </view>
  <view class="dance_matchRecommand">
    <view class="dance_matchTop">
      <view class="dance_matchFont">
        <view class="dance_matchTitle" />
        <view class="dance_matchInfo" />
      </view>
    </view>
    <view class="dance_matchBottom">
      <swiper v-if="matchList && 0 != matchList.length" class="match_swiper">
        <swiper-item v-for="(e, n) in matchList" :key="n" class="match_swiperItem">
          <view class="match_swiperItemBox">
            <view v-for="(e2, n2) in e" :key="n2" class="match_swiperBxItem" @click='toWebView("/matchDetail/" + e2.id)'>
              <view class="match_swiperBxItemTop">
                <image :src='e2.fileInfo && 0 != e2.fileInfo.length ? e2.fileInfo[0].url : "../../static/newImage/nohaveData.png"' />
              </view>
              <view class="match_swiperBxItemBottom">
                <view class="match_swiperBxItemBottomFont">{{ e2.name }}</view>
                <view class="match_swiperBxTimeBox">
                  <view class="match_swiperBxTimeBoxLeft">{{ _$s("87-" + a + "-" + o, "t0-0", (e2.registrationStartTime ? detailTime(e2.registrationStartTime) : "未知")) + _$s("87-" + a + "-" + o, "t0-1", (e2.registrationEndTime ? detailTime(e2.registrationEndTime) : "未知")) }}</view>
                  <view class="match_swiperBxTimeBoxRight">{{ e2.province ? e2.province : "未知" }}</view>
                </view>
              </view>
            </view>
          </view>
        </swiper-item>
      </swiper>
      <view v-if="matchList && 0 == matchList.length">
        <u-skeleton rows="9" :title="true" :loading="matchIsLoading">
          <u-empty mode="data" icon="../../static/img/common/zu_kong.png" />
        </u-skeleton>
      </view>
    </view>
  </view>
  <view class="dance_instutionRecommand">
    <view class="dance_instutionTop">
      <view class="dance_institutionFont" />
      <view class="dance_institutionTotal" @click='toWebView("/mechanism", "login")'>
        <image :src='"/static/newImage/littleArrow.png"' />
      </view>
    </view>
    <view class="dance_instutionBottom">
      <view v-if="company && company.length > 0">
        <view v-for="(e, r) in company" :key="e.id" class="dance_instutionBottomItem" @click="goDetail(e.id)">
          <view class="dance_instutionImgBox">
            <image class="dance_instutionImg" :src='e.logo ? e.logo : "../../static/newImage/nohaveData.png"' />
            <view class="dance_instutionAddress">
              <image class="dance_instutionAddressImg" :src='"/static/newImage/postionbg.png"' />
              <view class="dance_instutionAddressFont">{{ e.city ? "县" != e.city ? e.city : e.province : "未知" }}</view>
            </view>
          </view>
          <view class="dance_instutionInfo">
            <view class="dance_instutionInfoOne">{{ e.institutionName }}</view>
            <view class="dance_instutionInfoTwo">{{ e.address ? e.address : "未知" }}</view>
            <view class="dance_instutionInfoThree">
              <view v-for="(e2, n) in e.danceSpecie" :key="n" class="dance_instutionInfoTagItem">{{ e2.danceName }}</view>
            </view>
          </view>
        </view>
      </view>
      <view v-if="company && 0 == company.length">
        <u-skeleton rows="9" :title="true" :loading="instituteIsLoading">
          <u-empty mode="data" icon="../../static/img/common/zu_kong.png" />
        </u-skeleton>
      </view>
    </view>
  </view>
  <VersionPopup :data="lastVersionInfo" :versionShow="versionShow" :btnZbIsShow="btnZbIsShow" @dialogWithholdEvent="withholdEvent" @dialogUpdateEvent="updateEvent" />
  <DefineTarbar />
</view>
</template>

<script>
const __safeLog = function () {};
/**
 * home-index —— 逻辑部分由 app-service.js 原始模块 92fb 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} };
(function (t, e, n) {"use strict";(function(t){var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("127e")),a=i(n("ee10")),o=n("6c24"),s=i(n("a141")),u=n("1a2e"),c=i(n("ab63")),l={components:{VersionPopup:s.default,instColumn:c.default},data:function(){return{is_card_success:0,height:"",thumbnail:[],bannerIsLoading:!0,talkIsLoading:!0,teacherIsLoading:!0,videoIsLoading:!0,matchIsLoading:!0,instituteIsLoading:!0,currentPostion:[],indicatorDots:!1,autoplay:!0,interval:4e3,duration:500,scrollTop:0,tags:[{text:"\u6559\u5e08\u67e5\u8be2",color:"linear-gradient(to bottom,#8D85FF,#6156FF)",img:"../../static/newImage/teacherIcon.png",path:"/teacher",is_login:!0},{text:"\u673a\u6784\u67e5\u8be2",color:"linear-gradient(to bottom,#5FA2FD,#2A6AFF)",img:"../../static/newImage/institutionIcon.png",path:"/mechanism",is_login:"login"},{text:"\u626b\u7801\u6838\u9a8c",color:"linear-gradient(to bottom,#FDDC6E,#F0C63A)",img:"../../static/newImage/scanIcon.png",path:"qrcode",is_login:"login"},{text:"\u8bc1\u4e66\u590d\u6838",color:"linear-gradient(to bottom,#63ECA7,#42D289)",img:"../../static/newImage/certificateIcon.png",path:"/reprint",is_login:"login"}],notice:[],teacher:[],company:[],companyShow:!0,total:1,loadingType:0,page:1,loadingContentText:["\u4e0a\u62c9\u52a0\u8f7d\u6570\u636e...","\u52a0\u8f7d\u4e2d...","\u6682\u65e0\u66f4\u591a\u6570\u636e"],totalSize:0,pageSize:1,lastVersionInfo:{},versionShow:!1,btnZbIsShow:!0,listItem:[{id:0,title:"\u52a9\u529b\u897f\u85cf\u821e\u8e48\u6559\u80b2\u4e8b\u4e1a\uff0c\u8d4b\u80fd\u6587\u5316\u2026",time:"04-12"},{id:1,title:"\u52a9\u529b\u897f\u85cf\u821e\u8e48\u6559\u80b2\u4e8b\u4e1a\uff0c\u8d4b\u80fd\u6587\u5316\u2026",time:"04-12"},{id:2,title:"\u52a9\u529b\u897f\u85cf\u821e\u8e48\u6559\u80b2\u4e8b\u4e1a\uff0c\u8d4b\u80fd\u6587\u5316\u2026",time:"04-12"}],videoList:[],imgList:[{id:0}],matchList:[]}},onShow:function(){this.getApiBaseConfigPath()},onPullDownRefresh:function(){this.page=1,this.getInfo(),this.getVideo(),this.getMatch()},onReachBottom:function(){this.lower()},methods:{showInit:function(){this.$store.dispatch("change_value",0),this.videoIsLoading=!0,this.bannerIsLoading=!0,this.talkIsLoading=!0,this.teacherIsLoading=!0,this.instituteIsLoading=!0,this.matchIsLoading=!0,this.getHeight(),this.getInfo(),this.getVideo(),this.getMatch(),this.versionUp()},detailTime:function(t){return t.split("T")[0].split("-").join(".")},getApiBaseConfigPath:function(){var e=this;return(0,a.default)(r.default.mark((function n(){var i,a;return r.default.wrap((function(n){while(1)switch(n.prev=n.next){case 0:return i=uni.getStorageSync("isUpdatForced"),i&&uni.removeStorageSync("isUpdatForced"),n.next=4,e.getVersion();case 4:a=n.sent,__safeLog("log",a,"isNeedGetApiConfigPath"," at pages/home/index.vue:390"),uni.setStorageSync("apiConfigPath",o.system_config.apiBaseUrl),uni.setStorageSync("baseWebViewUrl",o.system_config.baseWebViewUrl),e.showInit();case 7:case"end":return n.stop()}}),n)})))()},getVersion:function(){var e=this;return(0,a.default)(r.default.mark((function n(){var i,a,s,u,c,l;return r.default.wrap((function(n){while(1)switch(n.prev=n.next){case 0:return i=o.system_config.cVersion,a=i.split("."),i[0]+"."+a[1],s={},n.next=6,e.$api.getLatest({isNeedGetApiConfigPath:!0}).then((function(t){s=t})).catch((function(t){}));case 6:if(200!=s.code){n.next=17;break}if(u=s.data,u.bigVersion,c=u.version,l=e.compareVersion(c,i,!0),__safeLog("log",l,"compObjs"," at pages/home/index.vue:431"),!(l.comp0<0||l.comp0>=0&&l.comp1<0||l.comp0>=0&&l.comp1>=0&&l.comp2<0)){n.next=16;break}return n.abrupt("return",!0);case 16:return n.abrupt("return",!1);case 17:case"end":return n.stop()}}),n)})))()},getVideo:function(){var t=this;this.videoList=[],this.$api.getHotVideo().then((function(e){e.data.map((function(e){-1!=e.videoJpg.indexOf("http://")&&(e.videoJpg="https://"+e.videoJpg.split("http://")[1]),t.videoList.push(e)})),t.videoIsLoading=!1}))},getMatch:function(){var t=this;this.matchList=[],this.$api.getMatchList().then((function(e){if(200==e.code){for(var n=0;n<e.data.length;n+=4)t.matchList.push(e.data.slice(n,n+4));t.matchIsLoading=!1}}))},getInitName:function(t){if(t)return t.substr(0,1)},goDetail:function(t){var e=uni.getStorageSync("token");e?uni.navigateTo({url:"/pages/institution_detail/institution_detail?institutionId=".concat(t)}):uni.showModal({content:"\u662f\u5426\u53bb\u767b\u5f55\uff1f",complete:function(t){if(t.confirm)return uni.navigateTo({url:"../login/index"})}})},detailDate:function(t){return t.split("T")[0]},getInfo:function(){var t=this;this.notice=[],this.teacher=[],this.company=[],this.page=1,this.$api.getHomeNoticeMessage().then((function(e){if(200===e.code){for(var n=[],i=0;i<e.data.length;i+=3)n.push(e.data.slice(i,i+3));t.notice=n,t.talkIsLoading=!1}})),this.$api.getBanner().then((function(e){200===e.code&&(t.thumbnail=e.data.reverse()),t.bannerIsLoading=!1})),this.$api.findRecommendedTeacher().then((function(e){200===e.code&&(t.teacher=e.data),t.teacherIsLoading=!1})),this.$api.authenticate().then((function(e){if(200===e.code)return t.is_card_success=e.data;102==e.code&&uni.showModal({content:e.msg,showCancel:!1,confirmColor:"#007aff",confirmText:"\u786e\u5b9a",success:function(t){t.confirm&&uni.navigateTo({url:"../login/index"})}})})),this.getList()},getHeight:function(){var t=this;uni.getSystemInfo({success:function(e){t.height=e.statusBarHeight}})},toWebView:function(t,e){var n=this;return(0,a.default)(r.default.mark((function i(){var a,o;return r.default.wrap((function(i){while(1)switch(i.prev=i.next){case 0:if(a=uni.getStorageSync("token"),"login"!==e||a){i.next=5;break}uni.showModal({content:"\u662f\u5426\u53bb\u767b\u5f55\uff1f",complete:function(t){if(t.confirm)return uni.navigateTo({url:"../login/index"})}}),i.next=21;break;case 5:if(!t||"qrcode"!==t){i.next=14;break}return i.next=8,n.$store.dispatch("requestPermissions","CAMERA");case 8:if(o=i.sent,1===o){i.next=13;break}return i.abrupt("return");case 13:return i.abrupt("return",uni.scanCode({onlyFromCamera:!0,success:function(t){var e=t.result.split("/#")[1]+"&show=1";uni.navigateTo({url:"../webview/index?linkVal="+e})}}));case 14:if("login"!==e||0!==n.is_card_success){i.next=16;break}return i.abrupt("return",uni.navigateTo({url:"../webview/index?linkVal=/homeRealName/3"}));case 16:if("/mechanism"!=t){i.next=18;break}return i.abrupt("return",uni.navigateTo({url:"/pages/institution/institution"}));case 18:if("/teacher"!=t){i.next=20;break}return i.abrupt("return",uni.navigateTo({url:"../webview/index?linkVal="+t}));case 20:uni.navigateTo({url:"../webview/index?linkVal="+t});case 21:case"end":return i.stop()}}),i)})))()},getList:function(t){var e=this;this.$api.findInstitutionList({currentPage:this.page,pageSize:10,queryString:"\u63a8\u8350"}).then((function(n){if(uni.stopPullDownRefresh(),200===n.code&&n.data){if(e.total=n.data.total,"addMore"==t){var i=n.data.data;i&&i.length>0&&(e.company=e.company.concat(i))}else e.company=n.data.data;e.company.length===n.data.total&&(e.loadingType=2),e.instituteIsLoading=!1}e.company.length>0?e.companyShow=!0:e.companyShow=!1}))},lower:function(t){if(2===this.loadingType)return this.loadingType=2;this.loadingType=1,this.page+=1,this.getList("addMore")},withholdEvent:function(){var t=this.lastVersionInfo.version;(0,u.cacheAndSetDeadTime)("dtFlagKey","dtFlagValue",""),uni.setStorageSync("holdLastVersion",t),this.versionShow=!1},updateEvent:function(){this.down(this.lastVersionInfo.url)},versionUp:function(){var t=this;return(0,a.default)(r.default.mark((function e(){return r.default.wrap((function(e){while(1)switch(e.prev=e.next){case 0:uni.getSystemInfo({success:function(e){"android"==e.platform&&t.androidCheckUpdate()}});case 1:case"end":return e.stop()}}),e)})))()},compareVersion:function(t,e,n){var i=t.split("."),r=e.split("."),a=i[0]>r[0]?1:i[0]<r[0]?-1:0,o=i[1]>r[1]?1:i[1]<r[1]?-1:0,s=i[2]>r[2]?1:i[2]<r[2]?-1:0;return n?{comp0:a,comp1:o,comp2:s}:1==a?2:-1==a?0:1==o?2:-1==o?0:1==s?1:0},androidCheckUpdate:function(){var t=this;return(0,a.default)(r.default.mark((function e(){var n,i,a,s,c,l,f,d,p,h;return r.default.wrap((function(e){while(1)switch(e.prev=e.next){case 0:return n=o.system_config.cVersion,i=n.split("."),n[0]+"."+i[1],a={},e.next=6,t.$api.getLatest().then((function(t){a=t})).catch((function(t){}));case 6:if(200!=a.code){e.next=33;break}if(s=a.data,s.bigVersion,c=s.version,t.lastVersionInfo=s,l=t.compareVersion(c,n),"0"!=l){e.next=18;break}return f=uni.getStorageSync("holdLastVersion"),f&&uni.removeStorageSync("holdLastVersion"),e.abrupt("return");case 18:if("1"!=l){e.next=29;break}if(d=(0,u.cacheAndSetDeadTime)("dtFlagKey",null),p=uni.getStorageSync("holdLastVersion"),"dtFlagValue"!=d||!p||!c||c!=p){e.next=25;break}return e.abrupt("return");case 25:t.versionShow=!0,t.btnZbIsShow=!0;case 27:e.next=33;break;case 29:h=uni.getStorageSync("holdLastVersion"),h&&uni.removeStorageSync("holdLastVersion"),t.versionShow=!0,t.btnZbIsShow=!1;case 33:case"end":return e.stop()}}),e)})))()},down:function(t){plus.runtime.openURL(t,(function(t){}))}}};e.default=l}).call(this,n("f3b9")["default"])}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "home-index"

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
