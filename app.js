/**
 * 旗赛生物邀请函小程序 - App
 * Keycell® 您的细胞研究守护者
 */
App({
  globalData: {
    userInfo: null,
    systemInfo: null
  },
  onLaunch() {
    const systemInfo = wx.getSystemInfoSync();
    this.globalData.systemInfo = systemInfo;

    // 云开发初始化
    if (wx.cloud) {
      wx.cloud.init({
        env: 'cloud1-d3g5nt06a96310a02',
        traceUser: true
      });
    }
  }
});
