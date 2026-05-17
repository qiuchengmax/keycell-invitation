# -*- coding: utf-8 -*-
"""生成公众号年会邀请函推文 - 微信编辑器兼容版"""
import base64, os

def img_to_b64(path):
    with open(path, 'rb') as f:
        data = f.read()
    ext = path.split('.')[-1]
    mime = 'image/png' if ext == 'png' else 'image/jpeg'
    return f'data:{mime};base64,{base64.b64encode(data).decode()}'

photo_b64 = img_to_b64(r'D:\WorkBuddy\2026-05-09-task-19\keycell-invitation\images\company-photo.jpg')

html = f'''<!DOCTYPE html>
<html><head><meta charset="UTF-8"></head>
<body style="margin:0;padding:0;background:#f5ede3;">

<!-- ========== 顶部品牌栏 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background:linear-gradient(135deg,#7B1818,#C62828);">
<tr><td align="center" style="padding:16px 20px;">
<p style="color:#FFD700;font-size:11px;font-weight:600;letter-spacing:4px;margin:0;">伯韬生物 · 旗赛生物</p>
</td></tr></table>

<!-- ========== 封面区 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#7B1818;">
<tr><td align="center" style="padding:35px 24px 28px;">

<!-- 5周年徽章 -->
<table cellpadding="0" cellspacing="0" border="1" style="margin:0 auto 16px;border-color:rgba(212,167,74,0.4);border-radius:40px;">
<tr><td align="center" style="padding:4px 22px;background:rgba(212,167,74,0.15);">
<span style="font-size:22px;font-weight:800;color:#FFD700;">5</span>
<span style="font-size:12px;color:rgba(255,215,0,0.75);letter-spacing:3px;margin-left:6px;">周 年 年 会</span>
</td></tr></table>

<!-- 品牌标识 -->
<p style="margin:0 0 10px;">
<span style="display:inline-block;padding:5px 20px;background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.18);border-radius:20px;font-size:12px;color:#F5C56E;letter-spacing:2px;">伯韬生物 · 旗赛生物</span>
</p>

<p style="font-size:13px;color:rgba(255,255,255,0.5);letter-spacing:6px;margin:0 0 12px;">— 邀 请 函 —</p>
<p style="font-size:26px;font-weight:700;color:#FFFFFF;letter-spacing:2px;line-height:1.4;margin:0 0 6px;">伯韬生物 & 旗赛生物</p>
<p style="font-size:16px;color:rgba(255,255,255,0.6);margin:0 0 12px;">五周年年会盛典</p>

<p style="display:inline-block;font-size:16px;font-weight:600;color:#FFD700;letter-spacing:3px;padding:6px 24px;background:rgba(212,167,74,0.1);border-radius:30px;margin:0 0 14px;">风雨5年相伴，携手共拓未来</p>

<br>
<p style="font-size:14px;color:rgba(255,255,255,0.55);letter-spacing:4px;margin:16px 0 0;">致初心 · 敬未来 · 共赴下一个五年</p>

</td></tr></table>

<!-- ========== 倒计时 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:0 16px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:-16px;background-color:#FFFDF5;border-radius:14px;box-shadow:0 2px 12px rgba(123,24,24,0.1);">
<tr><td align="center" style="padding:22px 16px;">
<p style="font-size:12px;color:#6B4C3B;letter-spacing:2px;margin:0 0 6px;">距 年 会 开 始</p>
<p style="font-size:32px;font-weight:700;color:#C62828;margin:0;font-family:Georgia,serif;">2026.5.22</p>
<p style="font-size:11px;color:#A0806E;margin:4px 0 0;">星期五 · 15:30</p>
</td></tr></table></td></tr></table>

<!-- ========== 公司风采 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:16px 16px 0;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FFFFFF;border-radius:14px;">
<tr><td style="padding:16px;">
<p style="font-size:17px;font-weight:600;color:#2C1810;margin:0 0 12px;">
<span style="display:inline-block;vertical-align:middle;width:28px;height:28px;background:#FCE4E4;border-radius:8px;text-align:center;line-height:28px;font-size:15px;margin-right:8px;">📸</span> 公司风采
</p>
<img src="{photo_b64}" style="width:100%;border-radius:10px;display:block;" alt="公司风采">
</td></tr></table></td></tr></table>

<!-- ========== 活动详情 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:16px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FFFFFF;border-radius:14px;">
<tr><td style="padding:18px 16px;">

<p style="font-size:17px;font-weight:600;color:#2C1810;margin:0 0 14px;">
<span style="display:inline-block;vertical-align:middle;width:28px;height:28px;background:#FCE4E4;border-radius:8px;text-align:center;line-height:28px;font-size:15px;margin-right:8px;">📅</span> 活动详情
</p>

<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF5F5;border-radius:10px;margin-bottom:10px;">
<tr><td style="padding:12px;">
<table cellpadding="0" cellspacing="0" border="0"><tr>
<td width="32" style="font-size:20px;padding-right:8px;vertical-align:middle;">📌</td>
<td style="vertical-align:middle;">
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0;">2026年5月22日（星期五）</p>
<p style="font-size:11px;color:#A0806E;margin:2px 0 0;">活动日期</p>
</td></tr></table>
</td></tr></table>

<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF5F5;border-radius:10px;margin-bottom:10px;">
<tr><td style="padding:12px;">
<table cellpadding="0" cellspacing="0" border="0"><tr>
<td width="32" style="font-size:20px;padding-right:8px;vertical-align:middle;">⏰</td>
<td style="vertical-align:middle;">
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0;">15:30 - 19:00</p>
<p style="font-size:11px;color:#A0806E;margin:2px 0 0;">活动时间</p>
</td></tr></table>
</td></tr></table>

<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF5F5;border-radius:10px;">
<tr><td style="padding:12px;">
<table cellpadding="0" cellspacing="0" border="0"><tr>
<td width="32" style="font-size:20px;padding-right:8px;vertical-align:middle;">📍</td>
<td style="vertical-align:middle;">
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0;">武汉光谷希尔顿酒店 · 大宴会厅</p>
<p style="font-size:11px;color:#A0806E;margin:2px 0 0;">武汉市东湖新技术开发区花山生态新城春和路 9 号</p>
</td></tr></table>
</td></tr></table>

</td></tr></table></td></tr></table>

<!-- ========== 关于年会 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:0 16px 16px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FFFFFF;border-radius:14px;">
<tr><td style="padding:18px 16px;">

<p style="font-size:17px;font-weight:600;color:#2C1810;margin:0 0 12px;">
<span style="display:inline-block;vertical-align:middle;width:28px;height:28px;background:#FCE4E4;border-radius:8px;text-align:center;line-height:28px;font-size:15px;margin-right:8px;">🎯</span> 关于年会
</p>

<p style="font-size:14px;color:#6B4C3B;line-height:1.9;margin:0 0 12px;">
诚挚邀请您莅临伯韬生物 & 旗赛生物「五周年年会盛典」。五年风雨兼程，我们深耕生物医药科研服务与细胞生物学领域，从初创到行业标杆，每一步成长都离不开您的支持与信任。值此五周年之际，我们以一场盛大的年会，致敬每一位同行者，携手共拓更加广阔的未来。
</p>

<p style="margin:0;">
<span style="display:inline-block;padding:4px 14px;background:#FCE4E4;border-radius:16px;font-size:12px;color:#C62828;font-weight:500;margin-right:6px;margin-bottom:6px;">五周年庆典</span>
<span style="display:inline-block;padding:4px 14px;background:#FCE4E4;border-radius:16px;font-size:12px;color:#C62828;font-weight:500;margin-right:6px;margin-bottom:6px;">感恩同行</span>
<span style="display:inline-block;padding:4px 14px;background:#FCE4E4;border-radius:16px;font-size:12px;color:#C62828;font-weight:500;margin-right:6px;margin-bottom:6px;">颁奖盛典</span>
<span style="display:inline-block;padding:4px 14px;background:#FCE4E4;border-radius:16px;font-size:12px;color:#C62828;font-weight:500;margin-bottom:6px;">幸运抽奖</span>
</p>

</td></tr></table></td></tr></table>

<!-- ========== 年会流程 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:0 16px 16px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FFFFFF;border-radius:14px;">
<tr><td style="padding:18px 16px;">

<p style="font-size:17px;font-weight:600;color:#2C1810;margin:0 0 16px;">
<span style="display:inline-block;vertical-align:middle;width:28px;height:28px;background:#FCE4E4;border-radius:8px;text-align:center;line-height:28px;font-size:15px;margin-right:8px;">📋</span> 年会流程
</p>

<!-- 流程1 - 签到 -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr>
<td width="16" valign="top" style="padding-top:6px;">
<table width="16"><tr><td width="12" height="12" style="background:#A0806E;border-radius:50%;border:3px solid #E8DDD5;"></td></tr></table>
</td>
<td width="12" valign="top" align="center">
<table width="2" height="50" style="background:#FFCDD2;"><tr><td></td></tr></table>
</td>
<td style="padding:4px 0 20px 10px;">
<p style="font-size:11px;color:#A0806E;font-weight:500;margin:0 0 3px;">15:30 - 16:00</p>
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0 0 2px;">嘉宾签到 · 自由交流</p>
<p style="font-size:12px;color:#6B4C3B;margin:0;">签到入场，精美茶歇</p>
</td>
</tr>
</table>

<!-- 流程2 - 致辞 -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr>
<td width="16" valign="top" style="padding-top:6px;">
<table width="16"><tr><td width="12" height="12" style="background:#7B1818;border-radius:50%;border:3px solid #EF9A9A;"></td></tr></table>
</td>
<td width="12" valign="top" align="center">
<table width="2" height="50" style="background:#FFCDD2;"><tr><td></td></tr></table>
</td>
<td style="padding:4px 0 20px 10px;">
<p style="font-size:11px;color:#A0806E;font-weight:500;margin:0 0 3px;">16:00 - 16:30</p>
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0 0 2px;">开幕致辞</p>
<p style="font-size:12px;color:#6B4C3B;margin:0;">伯韬生物 & 旗赛生物 创始人致辞</p>
</td>
</tr>
</table>

<!-- 流程3 - 参观 -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr>
<td width="16" valign="top" style="padding-top:6px;">
<table width="16"><tr><td width="12" height="12" style="background:#7B1818;border-radius:50%;border:3px solid #EF9A9A;"></td></tr></table>
</td>
<td width="12" valign="top" align="center">
<table width="2" height="50" style="background:#FFCDD2;"><tr><td></td></tr></table>
</td>
<td style="padding:4px 0 20px 10px;">
<p style="font-size:11px;color:#A0806E;font-weight:500;margin:0 0 3px;">16:30 - 17:00</p>
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0 0 2px;">参观公司</p>
<p style="font-size:12px;color:#6B4C3B;margin:0;">参观实验室及办公环境，感受企业文化与科研实力</p>
</td>
</tr>
</table>

<!-- 流程4 - 宴会 -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr>
<td width="16" valign="top" style="padding-top:6px;">
<table width="16"><tr><td width="12" height="12" style="background:#E53935;border-radius:50%;border:3px solid #FFCDD2;"></td></tr></table>
</td>
<td width="12" valign="top" align="center">
<table width="2" height="50" style="background:#FFCDD2;"><tr><td></td></tr></table>
</td>
<td style="padding:4px 0 20px 10px;">
<p style="font-size:11px;color:#A0806E;font-weight:500;margin:0 0 3px;">17:00 - 18:30</p>
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0 0 2px;">宴会时刻</p>
<p style="font-size:12px;color:#6B4C3B;margin:0;">美味佳肴 · 幸运抽奖 · 精彩表演</p>
</td>
</tr>
</table>

<!-- 流程5 - 闭幕 -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr>
<td width="16" valign="top" style="padding-top:6px;">
<table width="16"><tr><td width="12" height="12" style="background:#7B1818;border-radius:50%;border:3px solid #EF9A9A;"></td></tr></table>
</td>
<td width="12" valign="top">&nbsp;</td>
<td style="padding:4px 0 0 10px;">
<p style="font-size:11px;color:#A0806E;font-weight:500;margin:0 0 3px;">18:30 - 19:00</p>
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0 0 2px;">闭幕 · 合影留念</p>
<p style="font-size:12px;color:#6B4C3B;margin:0;">携手未来，相约下一个5年</p>
</td>
</tr>
</table>

</td></tr></table></td></tr></table>

<!-- ========== 重要嘉宾 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:0 16px 16px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FFFFFF;border-radius:14px;">
<tr><td style="padding:18px 16px;">

<p style="font-size:17px;font-weight:600;color:#2C1810;margin:0 0 14px;">
<span style="display:inline-block;vertical-align:middle;width:28px;height:28px;background:#FCE4E4;border-radius:8px;text-align:center;line-height:28px;font-size:15px;margin-right:8px;">🎤</span> 重要嘉宾
</p>

<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF5F5;border-radius:10px;margin-bottom:8px;">
<tr><td style="padding:12px 14px;">
<table cellpadding="0" cellspacing="0" border="0"><tr>
<td width="40" style="vertical-align:middle;">
<table width="38" height="38" style="border-radius:50%;background:#7B1818;"><tr><td align="center">
<span style="color:#FFFFFF;font-size:15px;font-weight:600;">王</span>
</td></tr></table>
</td>
<td style="vertical-align:middle;">
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0;">王翔</p>
<p style="font-size:12px;color:#6B4C3B;margin:2px 0 0;">伯韬生物 总经理</p>
</td></tr></table>
</td></tr></table>

<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF5F5;border-radius:10px;margin-bottom:8px;">
<tr><td style="padding:12px 14px;">
<table cellpadding="0" cellspacing="0" border="0"><tr>
<td width="40" style="vertical-align:middle;">
<table width="38" height="38" style="border-radius:50%;background:#7B1818;"><tr><td align="center">
<span style="color:#FFFFFF;font-size:15px;font-weight:600;">张</span>
</td></tr></table>
</td>
<td style="vertical-align:middle;">
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0;">张总</p>
<p style="font-size:12px;color:#6B4C3B;margin:2px 0 0;">伯韬生物 副总经理</p>
</td></tr></table>
</td></tr></table>

<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF5F5;border-radius:10px;">
<tr><td style="padding:12px 14px;">
<table cellpadding="0" cellspacing="0" border="0"><tr>
<td width="40" style="vertical-align:middle;">
<table width="38" height="38" style="border-radius:50%;background:#7B1818;"><tr><td align="center">
<span style="color:#FFFFFF;font-size:15px;font-weight:600;">李</span>
</td></tr></table>
</td>
<td style="vertical-align:middle;">
<p style="font-size:14px;font-weight:600;color:#2C1810;margin:0;">李总</p>
<p style="font-size:12px;color:#6B4C3B;margin:2px 0 0;">旗赛生物 运营总监</p>
</td></tr></table>
</td></tr></table>

</td></tr></table></td></tr></table>

<!-- ========== 报名参会 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:0 16px 16px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#7B1818;border-radius:14px;">
<tr><td align="center" style="padding:28px 20px;">

<p style="display:inline-block;padding:3px 18px;border:1px solid rgba(212,167,74,0.4);border-radius:16px;font-size:11px;color:#FFD700;letter-spacing:3px;margin:0 0 12px;">RSVP</p>
<p style="font-size:19px;font-weight:700;color:#FFFFFF;margin:0 0 8px;">报名参会</p>
<p style="font-size:13px;color:rgba(255,255,255,0.6);line-height:1.7;margin:0 0 20px;">席位有限，请尽早确认。<br>完成报名后我们将为您预留专属席位及伴手礼。</p>

<table cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;">
<tr><td>
<table cellpadding="0" cellspacing="0" border="0" style="background:rgba(255,255,255,0.12);border-radius:10px;margin-bottom:8px;width:260px;">
<tr>
<td width="32" align="center" style="font-size:16px;padding:10px 0 10px 10px;">📞</td>
<td style="padding:10px 14px 10px 0;">
<p style="font-size:11px;color:rgba(255,255,255,0.5);margin:0;">联系电话</p>
<p style="font-size:14px;color:#FFFFFF;margin:0;">139-XXXX-XXXX</p>
</td>
</tr></table>
</td></tr>

<tr><td>
<table cellpadding="0" cellspacing="0" border="0" style="background:rgba(255,255,255,0.12);border-radius:10px;width:260px;">
<tr>
<td width="32" align="center" style="font-size:16px;padding:10px 0 10px 10px;">💬</td>
<td style="padding:10px 14px 10px 0;">
<p style="font-size:11px;color:rgba(255,255,255,0.5);margin:0;">官方微信</p>
<p style="font-size:14px;color:#FFFFFF;margin:0;">139xxxxxxxx</p>
</td>
</tr></table>
</td></tr></table>

<p style="font-size:12px;color:rgba(255,255,255,0.4);margin:14px 0 0;text-align:center;">年会联系人：年会筹备组</p>

</td></tr></table></td></tr></table>

<!-- ========== 公司信息 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td style="padding:0 16px 20px;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#FFFFFF;border-radius:14px;">
<tr><td align="center" style="padding:22px 16px;">

<p style="font-size:18px;font-weight:700;color:#7B1818;letter-spacing:1px;margin:0 0 6px;">伯韬生物 · 旗赛生物</p>
<p style="display:inline-block;font-size:13px;font-weight:600;color:#C62828;letter-spacing:2px;padding:4px 18px;background:#FDF5F5;border-radius:20px;margin:0 0 14px;">风雨5年相伴，携手共拓未来</p>

<br>

<table cellpadding="0" cellspacing="0" border="0" style="background-color:#FDF8F5;border-radius:10px;margin:16px auto 0;">
<tr>
<td width="28" align="center" style="font-size:14px;padding:12px 4px 12px 12px;vertical-align:top;">📍</td>
<td style="padding:12px 14px 12px 0;">
<p style="font-size:10px;color:#A0806E;letter-spacing:1px;margin:0 0 2px;font-weight:500;">公司地址</p>
<p style="font-size:12px;color:#6B4C3B;margin:0;line-height:1.7;">湖北省武汉市江夏区豹澥街道高科园三路9号<br>武汉精准医疗产业基地北区-11栋3层</p>
<p style="margin:8px 0 0;"><a href="https://uri.amap.com/search?query=%E6%AD%A6%E6%B1%89%E7%B2%BE%E5%87%86%E5%8C%BB%E7%96%97%E4%BA%A7%E4%B8%9A%E5%9F%BA%E5%9C%B0%E5%8C%97%E5%8C%BA" style="display:inline-block;padding:5px 14px;background:#7B1818;color:#fff;font-size:11px;border-radius:14px;text-decoration:none;">🗺️ 高德地图导航</a></p>
</td>
</tr></table>

<p style="font-size:10px;color:#A0806E;margin:16px 0 0;padding-top:12px;border-top:1px solid #F0E6DE;">© 2026 伯韬生物 & 旗赛生物. All rights reserved.</p>

</td></tr></table></td></tr></table>

<!-- ========== 尾部署名 ========== -->
<table width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td align="center" style="padding:0 14px 20px;">
<p style="font-size:11px;color:#999;letter-spacing:2px;margin:0 0 4px;">分享给伙伴，共赴5周年之约</p>
<p style="font-size:10px;color:#bbb;margin:0;">长按识别二维码或搜索小程序「伯韬旗赛年会」在线报名</p>
</td></tr></table>

</body></html>
'''

output_path = r'D:\WorkBuddy\2026-05-09-task-19\keycell-invitation\wechat-article.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'生成完成: {output_path}')
print('已改用table布局，兼容微信编辑器')