<template>
<view class="jj-expandable-text">
  <view class="text" :class="{ expandable: !collapse }" :style='{ "line-height": 1.5 * lineHeight + "rpx", "max-height": collapse ? lineHeight * line * 1.5 + "rpx" : "100000px" }'>
    <view v-if="lines > line" class="btn" :class="{ clearboth: !collapse || line > 1 }" :style='{ height: 1.5 * lineHeight + "rpx" }' @click="collapse = !collapse">
      <text v-if="!useExpandSlot" class="opt-hint">{{ collapse ? expandText : foldText }}</text>
    </view>
    <text class="jj-content" />
  </view>
</view>
</template>

<script>
const __safeLog = function () {};
/**
 * dance-TextEllipsis —— 逻辑部分由 app-service.js 原始模块 6e1d 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} };
(function (t, e, n) {"use strict";(function(t){Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var n={name:"ExpandableText",props:{line:{type:[Number,String],default:1},lineHeight:{type:[Number],default:32},longText:{type:[String],default:""},useExpandSlot:{type:Boolean,default:!1},expandText:{type:String,default:"\u5c55\u5f00"},foldText:{type:String,default:"\u6536\u8d77"}},data:function(){return{isHide:!0,textHeight:0,collapse:!0}},watch:{longText:function(){var t=this;setTimeout((function(){var e=uni.createSelectorQuery().in(t);e.select(".jj-content").boundingClientRect((function(e){t.textHeight=e.height})).exec()}),100)}},mounted:function(){var t=this,e=uni.createSelectorQuery().in(this);setTimeout((function(){e.select(".jj-content").boundingClientRect((function(e){t.textHeight=e.height})).exec()}),200)},computed:{lines:function(){var e=0;if(this.textHeight>0&&this.lineHeight>0){var n=uni.upx2px(this.lineHeight);__safeLog("log","actual",n," at pages/dance/TextEllipsis.vue:282"),e=Math.ceil(this.textHeight/n)}return e}}};e.default=n}).call(this,n("f3b9")["default"])}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "dance-TextEllipsis"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>
