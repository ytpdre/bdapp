/* app-service.js module ecfd (verbatim) */
module.exports = function(t,e,n){"use strict";Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;var i={name:"Tarbar",data:function(){return{}},methods:{click1:function(t){},change1:function(t){this.$store.dispatch("change_value",t),uni.switchTab({url:this.$store.state.tarbar.list[t].path})}}};e.default=i}
