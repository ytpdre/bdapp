<template>
<view class="addCourseBox">
  <view class="addCourseItem">
    <view class="addCourseLeft" />
    <view class="addCourseSelect" @click="changedanceShow(true)">
      <view>{{ danceType }}</view>
      <image :src='"/static/newImage/courserightarrow.png"' />
    </view>
  </view>
  <view class="addCourseItem">
    <view class="addCourseLeft" />
    <view class="addCourseInput">
      <u--input placeholder="请输入课程标题" border="none" @change="changeCourse" />
    </view>
  </view>
  <view class="addCourseItem">
    <view class="addCourseLeft" />
    <view class="addCourseSelect" @click="changedanceNumShow(true)">
      <view>{{ danceNumText }}</view>
      <image :src='"/static/newImage/courserightarrow.png"' />
    </view>
  </view>
  <view class="addCourseItem">
    <view class="addCourseLeft" />
    <view class="addCourseInput">
      <u--input placeholder="请输入主讲教师" border="none" @change="changeTeacher" />
    </view>
  </view>
  <view class="addCourseBtn" @click="save" />
  <u-picker :show="danceshow" :title="title" :columns="danceColumns" @cancel="changedanceShow(false)" @confirm="danceconfirm" />
  <u-picker :show="dancenumshow" :title="title" :columns="columns" @cancel="changedanceNumShow(false)" @confirm="dancenumconfirm" />
</view>
</template>

<script>
/**
 * addcourse-addcourse —— 逻辑部分由 app-service.js 原始模块 aaf8 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";var i=n("47a9");Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;i(n("8a01")),n("1a2e");var r={data:function(){return{columns:[["\u5171\u4e00\u8282","\u5171\u4e8c\u8282","\u5171\u4e09\u8282","\u5171\u56db\u8282","\u5171\u4e94\u8282","\u5171\u516d\u8282","\u5171\u4e03\u8282","\u5171\u516b\u8282","\u5171\u4e5d\u8282","\u5171\u5341\u8282","\u5171\u5341\u4e00\u8282","\u5171\u5341\u4e8c\u8282","\u5171\u5341\u4e09\u8282","\u5171\u5341\u56db\u8282","\u5171\u5341\u4e94\u8282"]],danceColumns:[["\u4e2d\u56fd\u821e","\u82ad\u857e\u821e","\u56fd\u9645\u6807\u51c6\u821e"]],isdance:!1,courseList:[],danceshow:!1,dancenumshow:!1,title:"\u8bfe\u7a0b\u8282\u6570",courseValue:"",teacherValue:"",danceType:"\u8bf7\u9009\u62e9",danceNum:0,danceNumText:"\u8bf7\u9009\u62e9"}},methods:{changeCourse:function(t){this.courseValue=t},changeTeacher:function(t){this.teacherValue=t},changedanceShow:function(t){this.danceshow=t},changedanceNumShow:function(t){this.dancenumshow=t},danceconfirm:function(t){this.danceType=t.value[0],this.danceshow=!1},dancenumconfirm:function(t){var e=this;this.columns[0].map((function(n,i){n==t.value[0]&&(e.danceNum=i+1)})),this.danceNumText=t.value[0],this.dancenumshow=!1},save:function(){var t=this;if("\u8bf7\u9009\u62e9"==this.danceType)return uni.showToast({title:"\u8bf7\u9009\u62e9\u821e\u8e48\u7c7b\u578b",icon:"none"});if("\u8bf7\u9009\u62e9"==this.danceNum)return uni.showToast({title:"\u8bf7\u9009\u62e9\u8bfe\u7a0b\u8282\u6570",icon:"none"});if(""==this.courseValue)return uni.showToast({title:"\u8bf7\u586b\u5199\u8bfe\u7a0b\u6807\u9898",icon:"none"});if(""==this.teacherValue)return uni.showToast({title:"\u8bf7\u586b\u5199\u4e3b\u8bb2\u8001\u5e08",icon:"none"});var e=[{curriculumName:this.courseValue,chapter:this.danceNum,lecturer:this.teacherValue,danceType:this.danceType}];this.$api.saveOrUpdatCurriculum({curriculumForm:e}).then((function(e){200==e.code&&(uni.showToast({icon:"none",title:"\u6dfb\u52a0\u6210\u529f",success:function(){uni.navigateBack()}}),t.danceType="\u8bf7\u9009\u62e9",t.teacherValue="",t.courseValue="",t.danceNum=0,t.danceNumText="\u8bf7\u9009\u62e9")})).catch((function(t){uni.showToast({icon:"none",title:"\u6dfb\u52a0\u5931\u8d25"})}))},getList:function(){var t=this;this.$api.findMyCurriculum().then((function(e){e.data.map((function(e){t.courseList.push(e)}))}))}},onLoad:function(){this.getList()}};e.default=r}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "addcourse-addcourse"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>
