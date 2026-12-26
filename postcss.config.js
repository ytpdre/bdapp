// uni-app 2.x 标准 PostCSS 配置（支持样式内 // 行注释）
module.exports = {
  parser: require('postcss-comment'),
  plugins: [require('autoprefixer')()]
}
