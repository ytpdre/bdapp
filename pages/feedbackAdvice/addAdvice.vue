<template>
<view class="page_container">
  <view class="page_container_header">
    <NavigationTitle title="新增反馈" :slotStyle="slotStyle" />
  </view>
  <view class="page_container_content">
    <view class="box">
      <view class="title" />
      <view class="textAreaBox">
        <textarea class="textareaStyle" @blur='bindTextAreaBlur(e, "proTitle")' />
      </view>
      <view class="redTip" />
    </view>
    <view class="box">
      <view class="title" />
      <view class="textAreaBox">
        <textarea class="textareaStyle" @blur='bindTextAreaBlur(e, "phoneType")' />
      </view>
      <view class="redTip" />
    </view>
    <view class="box">
      <view class="title" />
      <view class="textAreaBox">
        <textarea class="textareaStyle_more" @blur='bindTextAreaBlur(e, "proDetail")' />
      </view>
      <view class="redTip" />
    </view>
    <view class="box">
      <view class="title" />
      <view class="selectBoxs">
        <view class="selectBox" :class="[{ active: 1 == this.activeIndex }]" @click="changeSelect(1)" />
        <view class="selectBox" :class="[{ active: 2 == this.activeIndex }]" @click="changeSelect(2)" />
      </view>
      <view class="redTip" />
    </view>
    <view class="submit" @click="handleSubmit" />
  </view>
  <AddFeedSuccessPopup :popupShow="popupShow" @dialogClose="close" />
</view>
</template>

<script>
/**
 * feedbackAdvice-addAdvice —— 逻辑部分由 app-service.js 原始模块 634e 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("127e")),a=i(n("ee10")),o=i(n("7ca3")),s=i(n("b249")),u=i(n("50f2")),c={components:{NavigationTitle:s.default,AddFeedSuccessPopup:u.default},data:function(){var t;return{slotStyle:(t={color:"#000",fontSize:"18px",fontFamily:"PingFangSC - RegularPingFang SC",fontWeight:400},(0,o.default)(t,"color","#1A1A1A"),(0,o.default)(t,"lineHeight","18px"),t),activeIndex:"0",popupShow:!1,proTitleNone:!1,phoneTypeNone:!1,proDetailNone:!1,frequencyNone:!1}},methods:{close:function(){this.popupShow=!1,uni.navigateBack({delta:1})},bindTextAreaBlur:function(t,e){t.target.value&&t.target.value.trim()&&(this[e]=t.target.value,this["".concat(e,"None")]=!1)},changeSelect:function(t){this.activeIndex=t,this.frequency=1==t?"\u7ecf\u5e38":"\u5076\u5c14",this.frequencyNone=!1},skipToH5Todo:function(t){uni.navigateTo({url:t})},handleSubmit:function(){var t=this;return(0,a.default)(r.default.mark((function e(){var n,i;return r.default.wrap((function(e){while(1)switch(e.prev=e.next){case 0:if(t.proTitleNone=!t.proTitle,t.phoneTypeNone=!t.phoneType,t.proDetailNone=!t.proDetail,t.frequencyNone=!t.frequency,t.proTitle&&t.phoneType&&t.proDetail&&t.frequency){e.next=6;break}return e.abrupt("return");case 6:return n={title:t.proTitle,model:t.phoneType,content:t.proDetail,frequency:t.frequency},uni.showLoading({title:"\u52a0\u8f7d\u4e2d"}),i={},e.next=11,t.$api.addFeedback(n).then((function(t){i=t,uni.hideLoading()})).catch((function(t){uni.hideLoading()}));case 11:200==i.code?t.popupShow=!0:uni.showToast({icon:"none",title:i.msg});case 12:case"end":return e.stop()}}),e)})))()}}};e.default=c}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "feedbackAdvice-addAdvice"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>

<style lang="scss">
/* 样式还原自 app-view.js 样式模块 5afe */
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
.page_container {width:100%;background-color:#f6f7f9;min-height:98vh}
.page_container_header {color:#05082e;background-color:#fff}
.page_container_content {background-color:#f6f7f9;padding:32upx}
.page_container_content .box {margin-bottom:32upx}
.page_container_content .box .title {font-size:30upx;font-weight:700;color:#575972;margin-bottom:18upx}
.page_container_content .box .textareaStyle {background-color:#fff;border-radius:8upx;width:93%;padding:21upx 24upx;color:#05082e}
.page_container_content .box .textareaStyle_more {background-color:#fff;border-radius:8upx;width:93%;padding:21upx 24upx;color:#05082e;min-height:300upx}
.page_container_content .box .textarea_placeholder {color:#b3b9c7;font-size:28upx}
.page_container_content .box .selectBoxs {display:flex}
.page_container_content .box .selectBoxs .selectBox {width:200upx;height:82upx;line-height:82upx;text-align:center;color:#575972;background:#e8ebf2;border-radius:16upx;margin-right:32upx}
.page_container_content .box .selectBoxs .active {background:#4c64fe;color:#fff}
.page_container_content .submit {width:78%;height:82upx;line-height:82upx;border-radius:41upx;text-align:center;color:#fff;background-color:#4d77ff;margin:120upx auto 0}
.page_container .redTip {margin:10upx 0 10upx 0;color:red;font-size:20upx}
</style>
