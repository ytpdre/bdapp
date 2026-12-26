<template>
<view class="column">
  <view class="column_left">
    <view class="company_con">
      <view v-for="(e, r) in list_left" :key="r" class="company_item" @click='toWebView("/homeMechanismDetail/" + e.id)'>
        <view>
          <image v-if="e.logo" :src="e.logo" />
          <view v-if="!(e.logo)">{{ (getInitName(e.institutionName)) }}</view>
        </view>
        <view class="company_name">{{ e.institutionName }}</view>
        <view class="company_tag">{{ e.introduction }}</view>
        <view class="company_address">
          <image :src='"/static/dance/address.png"' />
          <text>{{ e.address }}</text>
        </view>
      </view>
    </view>
  </view>
  <view class="column_right">
    <view class="company_con">
      <view v-for="(e, r) in list_right" :key="r" class="company_item" @click='toWebView("/homeMechanismDetail/" + e.id)'>
        <view>
          <image v-if="e.logo" :src="e.logo" />
          <view v-if="!(e.logo)">{{ (getInitName(e.institutionName)) }}</view>
        </view>
        <view class="company_name">{{ e.institutionName }}</view>
        <view class="company_tag">{{ e.introduction }}</view>
        <view class="company_address">
          <image :src='"/static/dance/address.png"' />
          <text>{{ e.address }}</text>
        </view>
      </view>
    </view>
  </view>
</view>
</template>

<script>
/**
 * instColumn —— 逻辑部分由 app-service.js 原始模块 bcbc 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";n.r(e);var i=n("5ddb"),r=n.n(i);for(var a in i)["default"].indexOf(a)<0&&function(t){n.d(e,t,(function(){return i[t]}))}(a);e["default"]=r.a}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "instColumn"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>
