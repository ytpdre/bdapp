<template>
<u-tabbar class="tarbar_style" :value="$store.state.tarbar.value" inactiveColor="#232323" activeColor="#000000" :fixed="true" :border="false" :placeholder="false" :safeAreaInsetBottom="false" @change="change1">
  <u-tabbar-item class="tarbar_item" :class='0 == $store.state.tarbar.value ? "ischoose" : ""' text="首页" @click="click1">
    <image class="tarbar_chooseimage" :src='"/static/newImage/choosehome.png"' />
    <image class="tarbar_image" :src='"/static/newImage/homepage.png"' />
  </u-tabbar-item>
  <u-tabbar-item class="tarbar_item" :class='1 == $store.state.tarbar.value ? "ischoose" : ""' text="知识中心" @click="click1">
    <image class="tarbar_chooseimage" :src='"/static/newImage/chooseknow.png"' />
    <image class="tarbar_image" :src='"/static/newImage/calendar-outlined@2x.png"' />
  </u-tabbar-item>
  <u-tabbar-item class="tarbar_item" :class='2 == $store.state.tarbar.value ? "ischoose" : ""' text="动态" @click="click1">
    <image class="tarbar_chooseimage" :src='"/static/newImage/choosedyna.png"' />
    <image class="tarbar_image" :src='"/static/newImage/dayState.png"' />
  </u-tabbar-item>
  <u-tabbar-item class="tarbar_item" :class='3 == $store.state.tarbar.value ? "ischoose" : ""' text="我的" @click="click1">
    <image class="tarbar_chooseimage" :src='"/static/newImage/my.png"' />
    <image class="tarbar_image" :src='"/static/newImage/mine.png"' />
  </u-tabbar-item>
</u-tabbar>
</template>

<script>
/**
 * DefineTarbar —— 逻辑部分由 app-service.js 原始模块 e9b5 还原（webpack CJS 形态，业务代码未改写）。
 * 内部依赖通过 @/internal/runtime 的原始模块注册表解析，保证与线上包行为一致。
 */
import __require from '@/internal/runtime'

const __module = { exports: {} }
(function (module, exports, n) {"use strict";n.r(e);var i=n("ecfd"),r=n.n(i);for(var a in i)["default"].indexOf(a)<0&&function(t){n.d(e,t,(function(){return i[t]}))}(a);e["default"]=r.a}).call(__module.exports, __module, __module.exports, __require)

const __options = __module.exports.default || __module.exports
delete __options.render
delete __options.staticRenderFns
__options.name = __options.name || "DefineTarbar"

// 以对象字面量导出，便于 uni-app 各端编译器静态识别组件 name 与选项
export default {
  ...__options,
  name: __options.name
}
</script>
