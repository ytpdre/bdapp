/* app-service.js module 5e00 (verbatim) */
module.exports = function(t,e,n){"use strict";var i=String.prototype.replace,r=/%20/g,a={RFC1738:"RFC1738",RFC3986:"RFC3986"};t.exports={default:a.RFC3986,formatters:{RFC1738:function(t){return i.call(t,r,"+")},RFC3986:function(t){return String(t)}},RFC1738:a.RFC1738,RFC3986:a.RFC3986}}
