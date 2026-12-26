/* app-service.js module cfea (verbatim) */
module.exports = function(t,e,n){"use strict";Object.defineProperty(e,"__esModule",{value:!0}),e.default=void 0;e.default={name:"DynamicTabs",props:["tabList","currentTab","onChange"],computed:{dynamicClassName:function(){var t=this;return function(e){return t.currentTab===e.name?"active":"inactive"}}}}}
