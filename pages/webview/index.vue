<template>
<view class="iframeView">
  <web-view class="webIframe" :webview-styles="webviewStyles" :src="pathSrc" :name="name" @message="reciveMessage" />
</view>
</template>

<script>
const __safeLog = function () {};
/**
 * webview-index —— 逻辑部分由 app-service.js 原始模块 665b 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} };
(function (t, e, n) {"use strict";(function(t){var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r,a,o=i(n("127e")),s=i(n("ee10")),u=n("6c24"),c={data:function(){return{statusBarH:0,pathSrc:"",name:"",webviewStyles:{progress:{color:"#d2373a"}}}},onLoad:function(t){if(a=uni.getSystemInfoSync(),t.externalUrl){var e=t.noNeedBar,n=a.windowHeight,i=a.statusBarHeight;if(this.$scope){var r=this.$scope.$getAppWebview();setTimeout((function(){var t=r.children()[0];t.setStyle(e?{height:n}:{top:i,height:n-i})}),200)}this.pathSrc=t.externalUrl}else{"undefined"!=typeof process&&process.env&&"h5"===process.env.UNI_PLATFORM||uni.showLoading({title:"\u52a0\u8f7d\u4e2d"}),this.resetOptions(t)};this.statusBarH=a.statusBarHeight},methods:{logout:function(){return(0,s.default)(o.default.mark((function t(){var e;return o.default.wrap((function(t){while(1)switch(t.prev=t.next){case 0:uni.removeStorageSync("token"),e=uni.getStorageSync("isUpdatForced"),e&&uni.removeStorageSync("isUpdatForced"),uni.reLaunch({url:"../login/index"});case 4:case"end":return t.stop()}}),t)})))()},feedback:function(){return(0,s.default)(o.default.mark((function t(){return o.default.wrap((function(t){while(1)switch(t.prev=t.next){case 0:uni.reLaunch({url:"../feedbackAdvice/index"});case 1:case"end":return t.stop()}}),t)})))()},reciveMessage:function(t){if("getToken"==t.detail.data[0].type){var e=this.$scope.$getAppWebview();r=e.children()[0];var n={token:uni.getStorageSync("token"),statusBarH:(a.platform,this.statusBarH)},i="?data="+JSON.stringify(n);r.evalJS("getToken('"+i+"')")}else"logout"==t.detail.data[0].type?this.logout():"feedback"==t.detail.data[0].type?this.feedback():"closeLoading"==t.detail.data[0].type?uni.hideLoading():"isPush"==t.detail.data[0].type?uni.setStorageSync("isPush",!1):"refreshToken"==t.detail.data[0].type&&uni.setStorageSync("token",t.detail.data[0].token)},resetOptions:function(e){var n=e.linkVal;if(-1!=e.linkVal.indexOf("/videoListClass")&&(e.Signature=encodeURIComponent(e.Signature)),delete e.linkVal,"{}"!==JSON.stringify(e)){var i=Object.keys(e).map((function(t){return"".concat(t,"=").concat(e[t])})).join("&");n+="?".concat(i)}switch("/setting"==n&&(n=n+"?version="+u.system_config.cVersion),e.path){case"external":this.pathSrc="https://www.baidu.com";break;default:var r=uni.getStorageSync("baseWebViewUrl");this.pathSrc=r+"#"+n,__safeLog("log",this.pathSrc,"this.pathSrc"," at pages/webview/index.vue:166");break}}}};e.default=c}).call(this,n("f3b9")["default"])}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "webview-index"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>
