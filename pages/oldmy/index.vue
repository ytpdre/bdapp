<template>
<view class="my">
  <view class="card" :style='"padding-top:" + height + "px"'>
    <view class="card_set">
      <image :src='"/static/dance/customerService.png"' @click='toWebView("/myChannel")' />
      <image :src='"/static/dance/setting.png"' @click='toWebView("/setting")' />
    </view>
    <view class="card_name">
      <image v-if="is_login && info.headAvatar" :src="info.headAvatar" @click="showModal(1)" />
      <view v-if="!is_login" class="default">
        <image :src='"/static/dance/defaultHeader.png"' />
      </view>
      <view class="card_real">
        <view @click="showModal(2)">
          <view />
          <view>{{ is_login ? info.fullName : "未登录" }}</view>
        </view>
        <view v-if="is_login" @click='!realName && toWebView("/homeRealName/4")'>{{ realName ? "已实名认证" : "实名认证" }}</view>
      </view>
    </view>
    <view class="card_menu">
      <view v-for="(e, n) in menu" :key="n" class="menu_item" @click="toWebView(e.path, e.login)">
        <view class="item_icon">
          <image :style='"width:" + 2 * e.width + "upx"' :src="e.icon" />
        </view>
        <view>{{ e.text }}</view>
      </view>
    </view>
  </view>
  <view class="my_body">
    <view v-if="is_teacher" class="camera">
      <view v-for="(e, r) in info.photoAlbum" :key="r" class="camera_item">
        <view v-if='"add" !== e' class="ca_img">
          <image :src="e.imgUrl" @click="look_img = e.imgUrl" />
          <view v-if="100 === e.checkState" class="modal_img">
            <image :src='"/static/dance/p_weishenhe.png"' />
            <view class="center">
              <image :src='"/static/dance/p_suo.png"' />
            </view>
          </view>
        </view>
        <view v-if='!("add" !== e)' class="ca_upload" @click='toWebView("/album")'>
          <view>
            <view />
            <view />
          </view>
        </view>
      </view>
    </view>
    <view class="certificate">
      <view class="tabs">
        <view v-for="(e, n) in tabs" :key="n" :class='tabsIndex === e.key ? "tabs_item active" : "tabs_item"' @click="tabsIndex = e.key, userInfo(e.key)">{{ e.text }}</view>
      </view>
      <view class="introduction">
        <view v-if="introduction.length <= 0" />
        <view v-for="(e, n) in introduction" :key="n" class="intr_item">
          <view class="text">
            <view class="tit">{{ e.tit }}</view>
            <view class="val" :style='"color:" + ("labelName" === e.key ? "#42D289" : "")'>{{ e.val }}</view>
          </view>
        </view>
      </view>
      <view class="honor">
        <view v-for="(e, r) in honor" :key="r" class="honor_list">
          <view v-if="e.prizeName" class="honor_item" :style='"background:" + (r % 2 === 0 ? honorColor[0] : honorColor[1])'>
            <view class="honor_l">
              <image v-if="100 === e.checkState" :src='"/static/dance/w_jiangxiang.png"' />
              <image v-if="100 !== e.checkState" :src='"/static/img/suohuojiangxiang.png"' />
              <text :style='100 === e.checkState ? "#CAC7D1" : ""'>{{ e.prizeName }}</text>
            </view>
            <image v-if="100 === e.checkState" :src='"/static/dance/daishenhe.png"' />
          </view>
          <view v-if="!(e.prizeName)" class="append_item" @click='toWebView("addPrize")'>
            <image v-if="2 === tabsIndex" :src='"/static/img/addNew.png"' />
          </view>
        </view>
      </view>
      <view class="curriculum">
        <view v-for="(e, r) in curriculum" :key="r" class="curr_lsit">
          <view v-if="e.curriculumName" class="list_img" :style='"background:" + (r % 2 === 0 ? curriculumSetting[0].color : curriculumSetting[1].color) + ";padding-right:" + (r % 2 === 0 ? "14upx" : "48upx")'>
            <text class="text">{{ e.curriculumName }}</text>
            <image :src="r % 2 === 0 ? curriculumSetting[0].back : curriculumSetting[1].back" />
            <image v-if="100 === e.checkState" class="modal" :src='"/static/dance/daishenhe.png"' />
          </view>
          <view v-if="!(e.curriculumName)" class="append_cuur" @click='toWebView("addCourse")'>
            <image v-if="3 === tabsIndex" :src='"/static/img/addNew.png"' />
          </view>
        </view>
      </view>
    </view>
  </view>
  <view v-if="look_img" class="look_img" @click='look_img = ""' @touchmove="stopPropagation(), preventDefault()">
    <image :src="look_img" />
  </view>
  <view :class='is_login && 2 === info.userType ? "not_version" : "version"'>{{ this.cVersion }}</view>
</view>
</template>

<script>
/**
 * oldmy-index —— 逻辑部分由 app-service.js 原始模块 0693 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var i=n("6c24"),r={data:function(){return{realName:!1,is_login:!1,height:"",look_img:"",honorColor:["#F4F3FA","#F2F5FA"],curriculumSetting:[{color:"linear-gradient(to bottom,#8D85FF,#6156FF)",back:"../../static/dance/back1.png"},{color:"linear-gradient(to bottom,#68A3FF,#358BFF)",back:"../../static/dance/back2.png"}],is_teacher:!1,menu:[{text:"\u4e2a\u4eba\u8d44\u6599",icon:"../../static/dance/xiaoren.png",width:"16",path:"/userInfo",login:!0},{text:"\u6d88\u606f\u4e2d\u5fc3",icon:"../../static/dance/youjian.png",width:"20",path:"/newsCenter/2"},{text:"\u6211\u7684\u8bc1\u4e66",icon:"../../static/dance/zhengshu.png",width:"13",path:"/certificate",login:!0},{text:"\u6211\u7684\u70b9\u8d5e",icon:"../../static/dance/menu4.png",width:"14",path:"/thumbs",login:!0}],camera:[{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"},{img:"../../static/dance/touxiang.jpg"}],introduction:[],tabsIndex:1,tabs:[{key:1,text:"\u4e2a\u4eba\u7b80\u4ecb"}],honor:[],curriculum:[],info:{},cVersion:""}},onShow:function(){var t=this;this.tabs=[{key:1,text:"\u4e2a\u4eba\u7b80\u4ecb"}],this.getHeight(),this.$api.getTeacherDetails({userId:uni.getStorageSync("user_id")}).then((function(e){t.is_teacher=2===e.data.userType||!1,t.realName=0!==e.data.userType,t.introduction=[{tit:"\u56fd\u7c4d",key:"nationality",val:""},{tit:"\u6027\u522b",key:"gender",val:""},{tit:"\u51fa\u751f\u5e74\u6708",key:"birth",val:""},{tit:"\u8bc1\u4ef6\u4fe1\u606f",key:"idCardNo",val:""},{tit:"\u90ae\u7bb1\u5730\u5740",key:"email",val:""}],2===e.data.userType&&(t.tabs.push({key:2,text:"\u6240\u83b7\u5956\u9879"},{key:3,text:"\u6267\u6559\u8bfe\u7a0b"}),t.introduction=[{tit:"\u4e13\u4e1a",key:"major",val:""},{tit:"\u4ece\u6559\u5e74\u9650",key:"teachingAge",val:""},{tit:"\u6bd5\u4e1a\u9662\u6821",key:"university",val:""},{tit:"\u6240\u5728\u5730\u70b9",key:"address",val:""},{tit:"\u6240\u5c5e\u673a\u6784",key:"institutionName",val:""},{tit:"\u8054\u7cfb\u65b9\u5f0f",key:"contact",val:""},{tit:"\u64c5\u957f\u821e\u79cd",key:"labelName",val:""},{tit:"\u4e2a\u4eba\u4ecb\u7ecd",key:"introduction",val:""}]),t.is_login=!0,e.data.photoAlbum&&e.data.photoAlbum.unshift("add"),t.info=e.data,t.userInfo(t.tabsIndex)})).catch((function(e){102===e.data.code&&(t.is_login=!1)})),this.camera.unshift({img:""}),this.cVersion=i.system_config.cVersion},methods:{getProfile:function(){},toWebView:function(t,e){return e&&!uni.getStorageSync("token")?uni.navigateTo({url:"../login/index"}):"/certificate"!==t||this.realName?void uni.navigateTo({url:"../webview/index?linkVal="+t}):uni.navigateTo({url:"../webview/index?linkVal=/homeRealName/4"})},getHeight:function(){var t=this;uni.getSystemInfo({success:function(e){t.height=e.statusBarHeight}})},showModal:function(t){return 1===t?this.look_img=this.info.headAvatar:2!==t||this.is_login?void 0:uni.showModal({content:"\u662f\u5426\u53bb\u767b\u5f55",complete:function(t){if(t.confirm)return uni.navigateTo({url:"../login/index"})}})},userInfo:function(t){var e=this;1===t&&this.$api.getPersonalProfile().then((function(t){var n=function(n){e.introduction.map((function(e){e.key===n&&(e.val=t.data[n]),"idCardNo"===e.key&&(e.val=t.data[e.key]&&t.data[e.key].replace(/^(.{1})(?:\d+)(.{1})$/,"$1****************$2")),"address"===e.key&&(e.val=t.data[e.key]&&t.data[e.key].split("//").join("")),"gender"===e.key&&(e.val=1==t.data[e.key]?"\u7537":0==t.data[e.key]?"\u5973":"")}))};for(var i in t.data)n(i)})),2===t&&this.$api.getAwards({userId:uni.getStorageSync("user_id")}).then((function(t){e.honor=[],t.data.map((function(t){e.honor.push(t)})),e.honor.push({prizeName:""})})),3===t&&this.$api.getCurriculum({userId:uni.getStorageSync("user_id")}).then((function(t){e.curriculum=[],t.data.map((function(t){e.curriculum.push(t)})),e.curriculum.push({curriculumName:""})}))}}};e.default=r}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "oldmy-index"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 4e03 */
.my .card .card_set {padding:48upx 0 32upx;text-align:right}
.my .card .card_name {display:flex;align-items:center;color:#fff}
.my .card .card_name .card_real {width:calc(100% - 144upx);display:flex;align-items:center;justify-content:space-between}
.my .card .card_name .default {width:120upx;height:120upx;background:#8d85ff;margin-right:24upx;border-radius:50%;display:flex;align-items:flex-end;justify-content:center}
.my .card .card_name .default image {width:80upx;height:86upx;margin-right:0}
.my .card .card_name image {width:120upx;height:120upx;border-radius:60upx;margin-right:24upx}
.my .card .card_menu {background:#fff;border-radius:24upx;display:flex;justify-content:space-between;padding:30upx 40upx;box-sizing:border-box;margin-top:50upx;color:#170d2f;font-size:28upx;box-shadow:0 10upx 14upx -6upx #f5f5f5}
.my .card .card_menu .menu_item {text-align:center}
.my .card .card_menu .menu_item .item_icon {width:80upx;height:80upx;border-radius:50%;background:#f2f1ff;margin:0 auto 20upx;display:flex;align-items:center;justify-content:center}
.my .my_body {padding:0 34upx}
.my .my_body .camera::-webkit-scrollbar {display:none}
.my .my_body .camera {display:flex;overflow-x:scroll;padding:32upx 0 0;box-sizing:border-box}
.my .my_body .camera .camera_item:nth-last-child(1) {margin-right:0}
.my .my_body .camera .camera_item {border-radius:16upx;margin-right:24upx}
.my .my_body .camera .camera_item .ca_img {width:212upx;height:212upx;border-radius:20upx;overflow:hidden;position:relative}
.my .my_body .camera .camera_item .ca_img .modal_img {width:100%;height:100%;top:0;left:0;position:absolute}
.my .my_body .camera .camera_item .ca_img .modal_img .center {position:absolute;left:0;right:0;top:0;bottom:0;margin:auto;display:flex;flex-direction:column;justify-content:center;align-items:center;color:#cac7d1;font-size:24upx}
.my .my_body .camera .camera_item .ca_img image {display:inline-block;width:100%;height:100%}
.my .my_body .camera .camera_item .ca_upload {width:212upx;height:212upx;white-space:nowrap;background:#eeedf1;border-radius:8upx;text-align:center;color:#cac7d1;font-size:28upx;display:flex;align-items:center;justify-content:center}
.my .my_body .certificate {margin-top:32upx}
.my .my_body .certificate .tabs {display:flex;align-items:center;margin-bottom:24upx}
.my .my_body .certificate .tabs .tabs_item {color:#675f7a;font-size:32upx;margin-right:48upx}
.my .my_body .certificate .tabs .active {color:#6156ff}
.my .my_body .certificate .introduction {padding:32upx;background:#fff;border-radius:16upx}
.my .my_body .certificate .introduction .intr_item {margin-bottom:24upx}
.my .my_body .certificate .introduction .intr_item .text {font-size:28upx;display:flex;justify-content:space-between}
.my .my_body .certificate .introduction .intr_item .text .tit {display:grid;width:118upx;color:#675f7a;white-space:nowrap}
.my .my_body .certificate .introduction .intr_item .text .val {color:#170d2f;width:calc(100% - 118upx);text-align:right}
.my .my_body .certificate .honor .honor_list .honor_item {display:flex;align-items:center;justify-content:space-between;margin-bottom:16upx;padding:40upx 46upx;box-sizing:border-box;border-radius:16upx}
.my .my_body .certificate .honor .honor_list .honor_item .honor_l {width:calc(100% - 92upx);display:flex;align-items:center}
.my .my_body .certificate .honor .honor_list .honor_item .honor_l span {display:inline-block}
.my .my_body .certificate .honor .honor_list .honor_item image {margin-right:30upx}
.my .my_body .certificate .honor .honor_list .append_item {background:#6156ff;color:#fff;display:flex;font-size:32upx;padding:40upx 46upx;box-sizing:border-box;border-radius:16upx;align-items:center;justify-content:center}
.my .my_body .certificate .honor .honor_list .append_item image {margin-right:16upx;width:46upx;height:44upx}
.my .my_body .certificate .curriculum .curr_lsit .list_img {width:100%;display:flex;justify-content:space-between;align-items:center;padding:0 48upx;box-sizing:border-box;color:#fff;font-size:42upx;border-radius:16upx;margin-bottom:32upx;position:relative}
.my .my_body .certificate .curriculum .curr_lsit .list_img .text {display:inline-block;width:70%}
.my .my_body .certificate .curriculum .curr_lsit .list_img .modal {width:92upx;position:absolute;top:0;right:0}
.my .my_body .certificate .curriculum .curr_lsit .list_img image {height:100%}
.my .my_body .certificate .curriculum .curr_lsit .append_cuur {background:#6156ff;color:#fff;display:flex;font-size:32upx;padding:40upx 46upx;box-sizing:border-box;border-radius:16upx;align-items:center;justify-content:center}
.my .my_body .certificate .curriculum .curr_lsit .append_cuur image {margin-right:16upx;width:46upx;height:44upx}
.my .look_img {position:fixed;width:100%;height:100%;top:0;left:0;background:rgba(0,0,0,.8);z-index:100;display:flex;align-items:center;justify-content:center}
.my .not_version {text-align:center;margin-top:20upx;font-size:30upx;color:#b3b9c7}
.my .version {position:absolute;left:50%;bottom:1%;-webkit-transform:translate(-50%,-50%);transform:translate(-50%,-50%);font-size:30upx;color:#b3b9c7}
</style>
