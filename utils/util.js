/**
 * 旗赛生物邀请函 - 工具函数
 */

/**
 * 格式化日期为 yyyy-MM-dd
 */
const formatDate = (date) => {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
};

/**
 * 格式化时间为 HH:mm
 */
const formatTime = (date) => {
  const h = String(date.getHours()).padStart(2, '0');
  const m = String(date.getMinutes()).padStart(2, '0');
  return `${h}:${m}`;
};

/**
 * 时间差计算（毫秒 → 天/时/分/秒）
 */
const parseDiff = (diff) => {
  if (diff <= 0) return { days: '00', hours: '00', minutes: '00', seconds: '00' };
  const d = Math.floor(diff / 86400000);
  const h = Math.floor((diff % 86400000) / 3600000);
  const m = Math.floor((diff % 3600000) / 60000);
  const s = Math.floor((diff % 60000) / 1000);
  return {
    days: String(d).padStart(2, '0'),
    hours: String(h).padStart(2, '0'),
    minutes: String(m).padStart(2, '0'),
    seconds: String(s).padStart(2, '0')
  };
};

/**
 * 显示操作反馈
 */
const showToast = (title, icon = 'none') => {
  wx.showToast({ title, icon, duration: 2000 });
};

/**
 * 确认对话框
 */
const showConfirm = (title, content) => {
  return new Promise((resolve) => {
    wx.showModal({
      title,
      content,
      confirmColor: '#1B6B9E',
      success: (res) => resolve(res.confirm)
    });
  });
};

module.exports = {
  formatDate,
  formatTime,
  parseDiff,
  showToast,
  showConfirm
};
