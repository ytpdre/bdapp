<template>
<view class="popup">
  <view class="popup-info">
    <view class="popup-content">
      <view class="topText" />
      <view class="version">{{ data.version }}</view>
      <view class="summary">{{ data.summary }}</view>
    </view>
    <view class="popup-btn">
      <view class="itemBtn remove" @click="remove" />
      <view class="itemBtn confirm" @click="update" />
    </view>
  </view>
</view>
</template>

<script>
/**
 * VersionPopup —— 逻辑部分由 app-service.js 原始模块 0b6d 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";n.r(e);var i=n("0069"),r=n.n(i);for(var a in i)["default"].indexOf(a)<0&&function(t){n.d(e,t,(function(){return i[t]}))}(a);e["default"]=r.a}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "VersionPopup"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 0766 */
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
.popup {position:fixed;left:0;right:0;top:0;height:100%;background-color:rgba(0,0,0,.6);z-index:9998}
.popup-info {background:url() no-repeat;background-size:100% 100%;position:fixed;width:550upx;top:50%;left:50%;-webkit-transform:translate(-50%,-50%);transform:translate(-50%,-50%);font-size:30upx;border-radius:20upx;z-index:9999}
.popup-content {height:550upx;padding:0 55upx 0 55upx}
.popup-content .topText {margin:139upx 0 16upx 0;font-size:42upx;font-weight:700;color:#fefdfd}
.popup-content .version {font-size:18upx;width:100upx;padding:0 10upx;height:38upx;line-height:38upx;text-align:center;background-color:#fff;color:#4587ff;border-radius:19upx}
.popup-content .summary {font-size:26upx;line-height:30upx;margin-top:190upx;height:290upx;overflow-y:auto;white-space:pre-wrap}
.popup-btn {margin:30upx 0 50upx 0;width:100%;display:flex;justify-content:space-around;align-items:center}
.popup-btn .itemBtn {width:200upx;height:72upx;line-height:72upx;text-align:center;border-radius:40upx;font-size:30upx;font-weight:700}
.popup-btn .itemBtn a {text-decoration:none;color:#fff}
.popup-btn .remove {background-color:#f6f7f9;color:#b3b9c7}
.popup-btn .confirm {background-color:#4c64fe;color:#fefdfd}
</style>
