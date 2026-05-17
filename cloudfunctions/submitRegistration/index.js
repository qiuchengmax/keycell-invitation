/**
 * 年会报名云函数
 * 接收报名数据，写入 registrations 集合
 */
const cloud = require('wx-server-sdk');

cloud.init({
  env: cloud.DYNAMIC_CURRENT_ENV
});

const db = cloud.database();

exports.main = async (event, context) => {
  const { name, company, phone, count, action } = event;

  // 获取报名总人数
  if (action === 'getCount') {
    try {
      const res = await db.collection('registrations').get();
      var total = 0;
      res.data.forEach(function (item) {
        total += item.count || 1;
      });
      return { code: 0, total: total };
    } catch (err) {
      return { code: -1, total: 0 };
    }
  }

  // 必填校验
  if (!name) {
    return { code: -1, msg: '姓名不能为空' };
  }
  if (!phone) {
    return { code: -1, msg: '手机号不能为空' };
  }
  if (!count) {
    return { code: -1, msg: '人数不能为空' };
  }

  try {
    // 查重：同一手机号是否已报名
    const existRes = await db.collection('registrations')
      .where({ phone })
      .get();

    if (existRes.data.length > 0) {
      return { code: -2, msg: '该手机号已报名' };
    }

    // 写入数据库
    const result = await db.collection('registrations').add({
      data: {
        name,
        company: company || '',
        phone,
        count: parseInt(count) || 1,
        createdAt: db.serverDate(),
        openid: cloud.getWXContext().OPENID
      }
    });

    return {
      code: 0,
      msg: '报名成功',
      id: result._id
    };

  } catch (err) {
    console.error('报名提交失败：', err);
    return {
      code: -3,
      msg: '提交失败，请稍后重试'
    };
  }
};
