/**
 * 伯韬&旗赛 5周年庆邀请函 - 首页
 * 风雨5年相伴，携手共拓未来
 */

const app = getApp();

Page({
  data: {
    // 动画控制
    showContent: false,

    // 活动信息
    event: {
      title: '伯韬生物 & 旗赛生物',
      date: '2026年5月22日',
      weekDay: '星期五',
      time: '09:00 - 13:00',
      companyAddress: '湖北省武汉市江夏区豹澥街道高科园三路9号武汉精准医疗产业基地北区-11栋3层',
      companyLatitude: 30.4558,
      companyLongitude: 114.4780,
      diningName: '武汉宴樽庭（慧谷大厦店）',
      diningAddress: '湖北省武汉市洪山区高新大道768号慧谷大厦1-3层',
      diningLatitude: 30.4955,
      diningLongitude: 114.4250,
      poster: ''
    },

    // 年会slogan
    slogan: '风雨5年相伴，携手共拓未来',

    // 年会流程
    agenda: [
      { time: '09:00-10:00', title: '莅临伯韬&旗赛 · 自由交流', subtitle: '签到入场，精美茶歇', type: 'sign' },
      { time: '10:00-11:00', title: '参观公司', subtitle: '参观实验室及办公环境，感受企业科研文化', type: 'talk' },
      { time: '11:00-11:30', title: '移步酒店', subtitle: '', type: 'break' },
      { time: '11:30开始', title: '宴会开始', subtitle: '结交好友，把酒言欢', type: 'dinner' },
      { time: '', title: '合影留念', subtitle: '携手未来，相约下一个5年', type: 'end' }
    ],

    // 联系人信息（关注我们 - 二维码）
    contact: {
      name: '年会筹备组'
    },

    // 公司信息
    company: {
      brands: '伯韬生物 · 旗赛生物'
    },

    // 分享配置
    shareInfo: {
      title: '伯韬生物 & 旗赛生物 · 5周年庆 · 5.22',
      path: '/pages/index/index'
    },

    // 倒计时
    countdown: {
      days: '00',
      hours: '00',
      minutes: '00',
      seconds: '00'
    },

    // 报名总人数
    totalCount: 0,

    // 报名表单
    form: {
      name: '',
      phone: '',
      count: '',
      company: ''
    },
    rsvpSubmitted: false,

    // 音乐播放状态
    musicPlaying: false
  },

  onLoad: function () {
    this.calcCountdown();
    this.startAnimation();
    this.loadTotalCount();

    // 开启分享到朋友圈
    wx.showShareMenu({
      withShareTicket: false,
      menus: ['shareAppMessage', 'shareTimeline']
    });

    // 延迟初始化背景音乐（InnerAudioContext：退出小程序自动停止）
    var self = this;
    setTimeout(function () {
      try {
        var bgm = wx.createInnerAudioContext({ useWebAudioImplement: true });
        bgm.src = '/images/yawarakana-hikari-1min.mp3';
        bgm.loop = true;
        bgm.onStop(function () {
          // 手动循环兜底：loop=true 在某些基础库不生效
          if (self.data.musicPlaying) {
            bgm.play();
          }
        });
        bgm.play();
        self._bgm = bgm;
        self.setData({ musicPlaying: true });
      } catch (e) {
        console.warn('BGM init failed:', e);
      }
    }, 500);
  },

  onShow: function () {
    this.startCountdown();
    this.loadTotalCount();
  },

  // 加载实时报名总人数
  loadTotalCount: function () {
    var self = this;
    wx.cloud.callFunction({
      name: 'submitRegistration',
      data: { action: 'getCount' },
      success: function (res) {
        if (res.result && res.result.code === 0) {
          self.setData({ totalCount: res.result.total });
        }
      },
      fail: function (err) {
        console.warn('加载报名人数失败:', err);
      }
    });
  },

  onHide: function () {
    if (this._timer) clearInterval(this._timer);
  },

  onUnload: function () {
    if (this._timer) clearInterval(this._timer);
    if (this._bgm) {
      this._bgm.destroy();
      this._bgm = null;
    }
  },

  startAnimation: function () {
    var self = this;
    setTimeout(function () {
      self.setData({ showContent: true });
    }, 100);
  },

  calcCountdown: function () {
    var eventDate = new Date('2026/5/22 09:00:00').getTime();
    var now = Date.now();
    var diff = eventDate - now;

    if (diff <= 0) {
      this.setData({
        'countdown.days': '00',
        'countdown.hours': '00',
        'countdown.minutes': '00',
        'countdown.seconds': '00'
      });
      return;
    }

    var days = Math.floor(diff / 86400000);
    diff = diff - days * 86400000;
    var hours = Math.floor(diff / 3600000);
    diff = diff - hours * 3600000;
    var minutes = Math.floor(diff / 60000);
    diff = diff - minutes * 60000;
    var seconds = Math.floor(diff / 1000);

    var pad = function (n) {
      return n < 10 ? '0' + n : '' + n;
    };

    this.setData({
      'countdown.days': pad(days),
      'countdown.hours': pad(hours),
      'countdown.minutes': pad(minutes),
      'countdown.seconds': pad(seconds)
    });
  },

  startCountdown: function () {
    var self = this;
    if (this._timer) clearInterval(this._timer);
    this._timer = setInterval(function () {
      self.calcCountdown();
    }, 1000);
  },

  openCompanyLocation: function () {
    var event = this.data.event;
    wx.openLocation({
      latitude: event.companyLatitude,
      longitude: event.companyLongitude,
      name: '旗赛生物',
      address: event.companyAddress,
      scale: 18
    });
  },

  openDiningLocation: function () {
    var event = this.data.event;
    wx.openLocation({
      latitude: event.diningLatitude,
      longitude: event.diningLongitude,
      name: event.diningName,
      address: event.diningAddress,
      scale: 18
    });
  },

  // ===== 报名表单输入 =====
  onNameInput: function (e) {
    this.setData({ 'form.name': e.detail.value });
  },
  onPhoneInput: function (e) {
    this.setData({ 'form.phone': e.detail.value });
  },
  onCountInput: function (e) {
    this.setData({ 'form.count': e.detail.value });
  },
  onCompanyInput: function (e) {
    this.setData({ 'form.company': e.detail.value });
  },

  // ===== 提交报名 =====
  submitRSVP: function () {
    var form = this.data.form;
    if (!form.name) { wx.showToast({ title: '请填写姓名', icon: 'none' }); return; }
    if (!form.phone) { wx.showToast({ title: '请填写电话', icon: 'none' }); return; }
    if (!form.count) { wx.showToast({ title: '请填写人数', icon: 'none' }); return; }

    var self = this;
    wx.showLoading({ title: '提交中...' });

    wx.cloud.callFunction({
      name: 'submitRegistration',
      data: {
        name: form.name,
        phone: form.phone,
        count: form.count,
        company: form.company || ''
      },
      success: function (res) {
        wx.hideLoading();
        if (res.result && res.result.code === 0) {
          self.setData({ rsvpSubmitted: true });
          self.loadTotalCount();
          wx.showToast({ title: '报名成功！', icon: 'success' });
        } else if (res.result && res.result.code === -2) {
          wx.showToast({ title: '该手机号已报名', icon: 'none' });
        } else {
          wx.showToast({ title: res.result.msg || '提交失败，请重试', icon: 'none' });
        }
      },
      fail: function () {
        wx.hideLoading();
        wx.showToast({ title: '提交失败，请稍后重试', icon: 'none' });
      }
    });
  },

  // ===== 背景音乐控制 =====
  toggleMusic: function () {
    var self = this;
    if (this.data.musicPlaying) {
      if (this._bgm) {
        try { this._bgm.pause(); } catch (e) {}
      }
      this.setData({ musicPlaying: false });
    } else {
      if (!this._bgm) {
        try {
          var bgm = wx.createInnerAudioContext({ useWebAudioImplement: true });
          bgm.src = '/images/yawarakana-hikari-1min.mp3';
          bgm.loop = true;
          bgm.onStop(function () {
            if (self.data.musicPlaying) { bgm.play(); }
          });
          this._bgm = bgm;
        } catch (e) {
          console.warn('BGM create failed:', e);
          return;
        }
      }
      try { this._bgm.play(); } catch (e) {}
      this.setData({ musicPlaying: true });
    }
  },

  onShareAppMessage: function () {
    var shareInfo = this.data.shareInfo;
    var event = this.data.event;
    return {
      title: shareInfo.title,
      path: shareInfo.path,
      imageUrl: event.poster || '/images/share-cover.png'
    };
  },

  onShareTimeline: function () {
    var shareInfo = this.data.shareInfo;
    var event = this.data.event;
    return {
      title: shareInfo.title,
      query: '',
      imageUrl: event.poster || '/images/share-cover.png'
    };
  }
});
