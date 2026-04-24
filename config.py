#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
培训通知/文案生成器 - 配置文件
包含文案模板、演示数据、样式配置
"""

# 文案类型
ANNOUNCEMENT_TYPES = [
    "培训通知",
    "邀请函",
    "招募文案",
    "课程介绍",
    "温馨提示",
    "感谢信"
]

# 样式风格
STYLE_TYPES = [
    ("正式商务", "formal", "适合对外发布、正式场合"),
    ("活泼亲切", "friendly", "适合内部推广、年轻团队"),
    ("简洁明了", "concise", "适合短信、邮件摘要")
]

# 培训类型
TRAINING_TYPES = [
    "新员工培训",
    "技能提升培训",
    "管理能力培训",
    "合规培训",
    "产品知识培训",
    "销售技巧培训",
    "领导力培训",
    "通用素质培训"
]

# 默认演示数据
DEMO_DATA = {
    "course_name": "AI赋能办公效能提升培训",
    "course_type": "技能提升培训",
    "trainer": "张明华 老师",
    "trainer_title": "资深AI应用专家",
    "training_date": "2026年5月15日（周五）",
    "training_time": "14:00-17:00",
    "location": "总部大楼3层培训室A",
    "target_audience": "全体员工",
    "max_participants": 50,
    "registration_deadline": "2026年5月10日",
    "contact_person": "人力资源部 李晓",
    "contact_phone": "分机 8888",
    "course_highlights": [
        "掌握ChatGPT、Midjourney等AI工具在工作中的应用",
        "提升日常办公效率30%以上",
        "实战演练，学完即可上手"
    ],
    "course_benefits": [
        "获得AI工具使用技能认证",
        "加入AI学习社群，持续更新",
        "优秀学员可获得1对1辅导机会"
    ],
    "registration_url": "http://training.company.com/register"
}

# 文案模板库
TEMPLATES = {
    "培训通知": {
        "formal": """【培训通知】

尊敬的{target_audience}：

为提升员工专业能力，公司计划开展"{course_name}"培训，现就相关事项通知如下：

一、培训基本信息
课程名称：{course_name}
培训类型：{course_type}
讲    师：{trainer}（{trainer_title}）
培训时间：{training_date} {training_time}
培训地点：{location}
参与人数：{max_participants}人

二、课程亮点
{highlights}

三、报名事项
报名截止：{registration_deadline}
报名方式：{registration_url}
咨询联系：{contact_person}（{contact_phone}）

请各部门积极组织人员参加培训，并于截止日前完成报名。

                        人力资源部
                        2026年4月24日""",

        "friendly": """🎉 培训通知 | {course_name}

亲爱的小伙伴们 👋

人力资源部给大家准备了一份超级实用的培训大礼包！🎁

📚 课程内容
「{course_name}」—— {course_type}

⏰ 时间：{training_date} {training_time}
📍 地点：{location}
👨‍🏫 讲师：{trainer}（{trainer_title}）

✨ 课程亮点
{highlights}

💪 你将获得
{benefits}

📝 如何报名？
Step 1：点击链接 {registration_url}
Step 2：填写报名信息
Step 3：等待确认通知

⏰ 报名截止：{registration_deadline}
👥 名额有限（{max_participants}人），先到先得！

如有疑问请联系：{contact_person}（{contact_phone}）

期待在培训现场见到你！🌟

                        人力资源部""",

        "concise": """【{course_name}】
📅 {training_date} {training_time}
📍 {location}
👨‍🏫 {trainer}
🔗 {registration_url}
⏰ 截止：{registration_deadline}
📞 {contact_person} {contact_phone}"""
    },

    "邀请函": {
        "formal": """邀  请  函

尊敬的_____领导：

为提升团队专业能力，我司定于{training_date}举办「{course_name}」培训，诚挚邀请您拨冗出席。

【培训安排】
课程名称：{course_name}
培训时间：{training_time}
培训地点：{location}
主    讲：{trainer}（{trainer_title}）

【课程简介】
本次培训聚焦{highlights}，旨在帮助参训人员掌握核心技能，提升工作效能。

敬请光临！

顺颂
时祺

                        人力资源部
                        2026年4月24日""",

        "friendly": """✨ 尊敬的领导：

您好！🌟

人力资源部将于{training_date}举办「{course_name}」培训，特此诚挚邀请您出席指导！

📋 培训信息
• 课程：{course_name}
• 时间：{training_time}
• 地点：{location}
• 主讲：{trainer}

此次培训特别邀请了{tracker}进行分享，相信一定能为大家带来满满的干货！📚

恳请您拨冗出席，共同见证团队成长！💪

此致
敬礼

                        人力资源部
                        联系人：{contact_person}""",

        "concise": """诚邀您出席「{course_name}」
📅 {training_date} {training_time}
📍 {location}
👨‍🏫 主讲：{trainer}"""
    },

    "招募文案": {
        "formal": """课程招募 | {course_name}

亲爱的同事们：

人力资源部重磅推出「{course_name}」培训课程，现面向全公司招募学员！

【课程详情】
• 课程类型：{course_type}
• 培训时间：{training_date} {training_time}
• 培训地点：{location}
• 招生人数：{max_participants}名
• 报名截止：{registration_deadline}

【课程亮点】
• {highlight_1}
• {highlight_2}
• {highlight_3}

【你将获得】
• {benefit_1}
• {benefit_2}
• {benefit_3}

【报名方式】
• 线上报名：{registration_url}
• 咨询联系：{contact_person}（{contact_phone}）

名额有限，请尽快报名！

                        人力资源部""",

        "friendly": """🎯 招募令 | 想要提升自己的你，机会来了！

👋 嘿！你在找提升自己的机会吗？

人力资源部给你准备了一份超值的培训大礼——「{course_name}」！

🔥 为什么值得来？
• 讲师大咖：{trainer}（{trainer_title}）
• 实用技能：{highlight_1}
• 实战演练：{highlight_2}
• 小班教学：仅限{max_participants}人

🎁 报名即享
• {benefit_1}
• {benefit_2}

📅 时间：{training_date} {training_time}
📍 地点：{location}

⏰ 截止：{registration_deadline}
🔗 报名：{registration_url}

快拉上小伙伴一起报名吧！👫

有任何问题找：{contact_person}（{contact_phone}）

🌟 期待与你相见！""",

        "concise": """「{course_name}」招募中！
⏰ {training_date} {training_time}
📍 {location}
👨‍🏫 {trainer}
🔗 {registration_url}
⏰ 截止{registration_deadline}
限额{max_participants}人！"""
    },

    "课程介绍": {
        "formal": """课程介绍 | {course_name}

课程概述
「{course_name}」是公司面向{target_audience}推出的{course_type}课程，由{traner}（{trainer_title}）主讲。

课程目标
通过系统化培训，帮助学员：
• 掌握{highlight_1}
• 提升{highlight_2}
• 增强{highlight_3}

课程大纲
第一部分：理论基础
第二部分：实战演练
第三部分：案例分析
第四部分：总结答疑

课程收益
完成培训后，学员将获得：
• {benefit_1}
• {benefit_2}
• {benefit_3}

培训安排
• 时间：{training_date} {training_time}
• 地点：{location}
• 时长：3小时

适合人群
{target_audience}

                        人力资源部""",

        "friendly": """📚 课程介绍 | {course_name}

✨ 你好，我是「{course_name}」

这是一门为{target_audience}量身打造的{course_type}课程！

👨‍🏫 关于讲师
{traner}
{traner_title}
10年+行业经验，培训学员10000+

📖 课程内容
🔹 {highlight_1}
🔹 {highlight_2}
🔹 {highlight_3}

💪 你能学到什么？
✅ {benefit_1}
✅ {benefit_2}
✅ {benefit_3}

📅 开课信息
时间：{training_date} {training_time}
地点：{location}
名额：{max_participants}人

🎯 适合谁？
{target_audience}

🔗 立即报名：{registration_url}

🌟 期待与你一起成长！""",

        "concise": """「{course_name}」
{traner} | {course_type}
📅 {training_date}
📍 {location}
🔗 {registration_url}"""
    },

    "温馨提示": {
        "formal": """【培训温馨提示】

亲爱的学员：

您好！您已成功报名「{course_name}」，以下是培训前温馨提示：

📋 培训信息
• 时间：{training_date} {training_time}
• 地点：{location}

📝 培训准备
1. 请提前15分钟到达培训地点签到
2. 请携带笔记本和笔
3. 如需下载资料，请确保手机流量充足

📱 注意事项
1. 培训期间请将手机调至静音
2. 如有疑问可在答疑环节提问
3. 培训结束后请填写反馈问卷

❓ 咨询联系
{contact_person}（{contact_phone}）

期待您的参与！

                        人力资源部""",

        "friendly": """🌟 培训提醒 | {course_name}

嗨，小伙伴！

「{course_name}」明天就要开课啦！🎉

⏰ 时间：{training_date} {training_time}
📍 地点：{location}

📝 温馨提醒
✅ 提前15分钟到场哦～
✅ 带上你的笔记本 ✏️
✅ 记得充满手机电量 🔋

💡 培训小贴士
• 培训中有互动环节，积极参与效果更好！
• 遇到问题随时举手问老师 🙋
• 培训后记得填写反馈表，帮助我们做得更好！

有任何问题：
{contact_person}
{contact_phone}

明天见！不见不散！👋

                        人力资源部""",

        "concise": """【提醒】{course_name}
📅 {training_date} {training_time}
📍 {location}
⏰ 请提前15分钟到场"""
    },

    "感谢信": {
        "formal": """【培训感谢信】

亲爱的学员：

感谢您参加「{course_name}」培训！

📊 培训回顾
• 课程：{course_name}
• 时间：{training_date}
• 地点：{location}
• 讲师：{trainer}

🎯 课程总结
本次培训聚焦{highlight_1}、{highlight_2}等核心内容，帮助学员系统掌握相关技能。

📚 后续支持
1. 课程资料已上传至学习平台
2. 学员群已建立，可持续交流
3. 如有疑问可随时联系讲师

📝 反馈邀请
请您抽出3分钟完成培训反馈问卷，您的意见对我们很重要！

🔗 反馈链接：{registration_url}

再次感谢您的参与！

                        人力资源部
                        2026年月日""",

        "friendly": """🌟 感谢有你 | {course_name}

亲爱的学员：

感谢你参加「{course_name}」！💖

昨天的培训因为有你而精彩！👏

📸 精彩瞬间
• 认真听讲的你 💪
• 积极参与互动的你 🙌
• 认真做笔记的你 📝

📚 下一步行动
🔹 课程PPT已发到邮箱
🔹 录屏视频稍后上传
🔹 加入学员群持续交流

💡 你的反馈很重要
花1分钟填写反馈表：
{registration_url}

你的建议将帮助我们做得更好！

有任何问题随时联系我：
{contact_person}（{contact_phone}）

🌟 感谢，期待下次相见！

                        人力资源部""",

        "concise": """感谢参加「{course_name}」！
资料已发至邮箱，有问题联系{contact_person}。
🔗 反馈：{registration_url}"""
    }
}


# 演示数据列表
DEMO_ANNOUNCEMENTS = [
    {
        "id": "demo1",
        "title": "AI赋能办公效能提升培训通知",
        "type": "培训通知",
        "style": "正式商务",
        "content": """【培训通知】

尊敬的全体员工：

为提升员工AI应用能力，公司计划开展"AI赋能办公效能提升培训"，现就相关事项通知如下：

一、培训基本信息
课程名称：AI赋能办公效能提升培训
培训类型：技能提升培训
讲    师：张明华 老师（资深AI应用专家）
培训时间：2026年5月15日（周五）14:00-17:00
培训地点：总部大楼3层培训室A
参与人数：50人

二、课程亮点
• 掌握ChatGPT、Midjourney等AI工具在工作中的应用
• 提升日常办公效率30%以上
• 实战演练，学完即可上手

三、报名事项
报名截止：2026年5月10日
报名方式：http://training.company.com/register
咨询联系：人力资源部 李晓（分机 8888）

请各部门积极组织人员参加培训，并于截止日前完成报名。

                        人力资源部
                        2026年4月24日""",
        "created_at": "2026-04-24 09:00"
    },
    {
        "id": "demo2",
        "title": "新员工培训招募文案",
        "type": "招募文案",
        "style": "活泼亲切",
        "content": """🎯 招募令 | 想要提升自己的你，机会来了！

👋 嘿！你在找提升自己的机会吗？

人力资源部给你准备了一份超值的培训大礼——「新员工入职培训」！

🔥 为什么值得来？
• 讲师大咖：王芳老师（资深HR专家）
• 实用技能：快速融入团队
• 实战演练：模拟真实工作场景
• 小班教学：仅限30人

🎁 报名即享
• 系统化培训资料包
• 1对1导师辅导机会

📅 时间：2026年5月20日 09:00-17:00
📍 地点：总部大楼5层会议室

⏰ 截止：2026年5月15日
🔗 报名：http://training.company.com/register

快拉上小伙伴一起报名吧！👫

有任何问题找：小陈（分机 6666）

🌟 期待与你相见！""",
        "created_at": "2026-04-23 14:30"
    },
    {
        "id": "demo3",
        "title": "领导力培训邀请函",
        "type": "邀请函",
        "style": "正式商务",
        "content": """邀  请  函

尊敬的_____领导：

为提升中层管理者的领导能力，公司定于2026年6月10日举办「中层管理者领导力提升」培训，诚挚邀请您拨冗出席。

【培训安排】
课程名称：中层管理者领导力提升
培训时间：09:00-17:00
培训地点：总部大楼4层多功能厅
主    讲：陈志强（国内知名领导力专家）

【课程简介】
本次培训聚焦战略思维、团队激励、绩效管理等核心领导力要素，帮助管理者全面提升管理效能。

敬请光临！

顺颂
时祺

                        人力资源部
                        2026年4月24日""",
        "created_at": "2026-04-24 10:00"
    }
]
