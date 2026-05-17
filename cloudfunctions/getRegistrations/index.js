/**
 * 报名数据查询云函数
 * 通过 HTTP 触发访问，需在云开发控制台开启 HTTP 访问服务
 */
const cloud = require('wx-server-sdk');

cloud.init({
  env: cloud.DYNAMIC_CURRENT_ENV
});

const db = cloud.database();

exports.main = async (event, context) => {
  const { action, pwd } = event;

  // 简单密码保护（可在云开发控制台设置环境变量 REG_PWD 覆盖）
  const correctPwd = process.env.REG_PWD || 'keycell2026';
  if (pwd !== correctPwd) {
    return { code: -1, msg: '密码错误' };
  }

  try {
    const res = await db.collection('registrations')
      .orderBy('createdAt', 'desc')
      .get();

    const list = res.data.map(item => ({
      姓名: item.name,
      电话: item.phone,
      人数: item.count || 1,
      单位: item.company || '',
      报名时间: item.createdAt
        ? new Date(item.createdAt).toLocaleString('zh-CN', { timeZone: 'Asia/Shanghai' })
        : ''
    }));

    const total = list.reduce((sum, item) => sum + item.人数, 0);

    return {
      code: 0,
      total: total,
      count: list.length,
      list: list
    };
  } catch (err) {
    console.error('查询失败：', err);
    return { code: -2, msg: '查询失败' };
  }
};
