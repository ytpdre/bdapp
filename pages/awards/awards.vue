<template>
<view class="awards_box">
  <view v-for="(e, r) in awards_list" :key="r" class="awards_item">
    <view class="awards_name">{{ e.prizeName }}</view>
    <view class="awards_img">
      <image class="awards_editImg" :src='"/static/newImage/edit.png"' @click="changeShow(e)" />
      <actionover v-if="e.disabled" class="actionOverBox" :id="e.id" @deleteCourse="deleteCourse(e)" />
    </view>
    <view v-if="100 == e.checkState" class="awards_hide">
      <image :src='"/static/newImage/p_suo.png"' />
    </view>
  </view>
  <view class="awards_btn" @click="goAddAwards()" />
  <u-popup :show="show" round="5" mode="center">
    <view class="deleteBox">
      <view class="deleteConfirmFont" />
      <view class="deleteBtn">
        <view class="deleteCancel" @click="changePopShow" />
        <view class="deleteConfirm" @click="confirm" />
      </view>
    </view>
  </u-popup>
  <u-popup :show="addShowVisibile" round="5" bgColor="#F2F4F7" :closeable="true" @close="close">
    <view class="addCourse_Input">
      <view class="addCourse_InputBox">
        <view class="addCourse_title" />
        <view class="addCourse_InputSt">
          <u--input placeholder="请输入奖项名称" border="none" @change="changeInput" />
        </view>
      </view>
      <view class="addCourse_Btn" @click="addCourse()" />
    </view>
  </u-popup>
</view>
</template>

<script>
/**
 * awards-awards —— 逻辑部分由 app-service.js 原始模块 bd18 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var r=i(n("7ca3"));function a(t,e){var n=Object.keys(t);if(Object.getOwnPropertySymbols){var i=Object.getOwnPropertySymbols(t);e&&(i=i.filter((function(e){return Object.getOwnPropertyDescriptor(t,e).enumerable}))),n.push.apply(n,i)}return n}function o(t){for(var e=1;e<arguments.length;e++){var n=null!=arguments[e]?arguments[e]:{};e%2?a(Object(n),!0).forEach((function(e){(0,r.default)(t,e,n[e])})):Object.getOwnPropertyDescriptors?Object.defineProperties(t,Object.getOwnPropertyDescriptors(n)):a(Object(n)).forEach((function(e){Object.defineProperty(t,e,Object.getOwnPropertyDescriptor(n,e))}))}return t}var s={data:function(){return{awards_list:[],actions:[{text:"\u9009\u9879\u4e00"},{text:"\u9009\u9879\u4e8c"},{text:"\u9009\u9879\u4e09"}],show:!1,addShowVisibile:!1,valueInput:"",currentItem:{}}},methods:{changeShow:function(t){var e=this;this.awards_list.map((function(n,i){t.id==n.id&&e.$set(e.awards_list,i,o(o({},t),{},{disabled:!t.disabled}))}))},changePopShow:function(){this.show=!1},deleteCourse:function(t){this.currentItem=t,this.show=!0},goAddAwards:function(){this.addShowVisibile=!0},confirm:function(){var t=this;this.$api.removeAwards({id:this.currentItem.id}).then((function(e){200==e.code&&(uni.showToast({icon:"none",title:"\u5220\u9664\u6210\u529f"}),t.getList(),t.show=!1)})).catch((function(t){uni.showToast({icon:"none",title:"\u5220\u9664\u5931\u8d25"})}))},changeInput:function(t){this.valueInput=t},close:function(){this.addShowVisibile=!1},addCourse:function(){var t=this,e=[{prizeName:this.valueInput}],n=e.map((function(t){return{prizeName:t.prizeName,prizeNameId:null}}));this.$api.saveOrUpdatAwards({prizeForms:n}).then((function(e){200==e.code&&(uni.showToast({icon:"none",title:"\u6dfb\u52a0\u6210\u529f"}),t.valueInput="",t.addShowVisibile=!1,t.getList())})).catch((function(t){uni.showToast({icon:"none",title:"\u6dfb\u52a0\u5931\u8d25"})}))},getList:function(){var t=this;this.awards_list=[],this.$api.findMyAwards().then((function(e){e.data.map((function(e){t.awards_list.push(e)}))}))}},onLoad:function(){this.getList()}};e.default=s}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "awards-awards"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>
