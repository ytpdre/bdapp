module.exports = {
  // uni-app 由 @dcloudio/vue-cli-plugin-uni 接管
  transpileDependencies: ['@dcloudio/uni-ui', 'uview-ui'],
  // H5 部署在子路径时（如 GitHub Pages 的 /bdapp/）通过 PUBLIC_PATH 传入，默认根路径
  publicPath: process.env.PUBLIC_PATH || '/'
}
