/* 极简 webpack 运行时（对应 app-service.js 中的 n() / __webpack_require__） */
'use strict'
var registry = require('./registry.js')
var cache = {}

function __require(id) {
  if (cache[id]) return cache[id].exports
  var mod = { i: id, l: false, exports: {} }
  cache[id] = mod
  var fn = registry[id]
  if (!fn) throw new Error('[reconstructed] module not found: ' + id)
  fn.call(mod.exports, mod, mod.exports, __require)
  mod.l = true
  return mod.exports
}

__require.d = function (exports, name, getter) {
  if (!Object.prototype.hasOwnProperty.call(exports, name)) {
    Object.defineProperty(exports, name, { enumerable: true, get: getter })
  }
}
__require.r = function (exports) {
  if (typeof Symbol !== 'undefined' && Symbol.toStringTag) {
    Object.defineProperty(exports, Symbol.toStringTag, { value: 'Module' })
  }
  Object.defineProperty(exports, '__esModule', { value: true })
}
__require.n = function (m) {
  var g = m && m.__esModule ? function () { return m['default'] } : function () { return m }
  __require.d(g, 'a', g)
  return g
}
__require.o = function (o, p) { return Object.prototype.hasOwnProperty.call(o, p) }
__require.p = '/'
__require.modules = registry
module.exports = __require
