#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
培训通知/文案生成器 - 核心生成模块
负责文案生成、模板管理、数据存储、导出功能
"""

import json
import os
from datetime import datetime
from config import TEMPLATES, DEMO_DATA, DEMO_ANNOUNCEMENTS


class AnnouncementGenerator:
    """文案生成器类"""

    def __init__(self, data_dir="data"):
        """初始化生成器"""
        self.data_dir = data_dir
        self.history_file = os.path.join(data_dir, "announcements.json")
        self.ensure_data_dir()

    def ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)

    def load_history(self):
        """加载历史文案"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def save_history(self, history):
        """保存历史文案"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存失败: {e}")
            return False

    def generate(self, announcement_type, style, form_data):
        """生成文案

        Args:
            announcement_type: 文案类型
            style: 样式风格
            form_data: 表单数据

        Returns:
            生成的大纲文本
        """
        # 获取模板
        templates = TEMPLATES.get(announcement_type, {})
        template = templates.get(style, templates.get("formal", ""))

        if not template:
            return "❌ 未找到对应的模板"

        # 准备填充数据
        data = self._prepare_data(form_data)

        # 填充模板
        content = self._fill_template(template, data)

        return content

    def _prepare_data(self, form_data):
        """准备填充数据"""
        # 合并默认数据
        data = DEMO_DATA.copy()
        data.update(form_data)

        # 处理亮点列表
        highlights = form_data.get("course_highlights", "")
        if isinstance(highlights, str):
            highlight_list = [h.strip() for h in highlights.split('\n') if h.strip()]
        else:
            highlight_list = highlights

        # 格式化亮点
        if announcement_type := form_data.get("announcement_type"):
            pass

        # 返回格式化后的亮点
        formatted_highlights = '\n'.join([f"• {h}" for h in highlight_list[:5]])
        data["highlights"] = formatted_highlights

        # 处理收益列表
        benefits = form_data.get("course_benefits", "")
        if isinstance(benefits, str):
            benefit_list = [b.strip() for b in benefits.split('\n') if b.strip()]
        else:
            benefit_list = benefits

        # 格式化收益
        if len(benefit_list) >= 3:
            data["highlight_1"] = highlight_list[0] if highlight_list else "待补充"
            data["highlight_2"] = highlight_list[1] if len(highlight_list) > 1 else "待补充"
            data["highlight_3"] = highlight_list[2] if len(highlight_list) > 2 else "待补充"
            data["benefit_1"] = benefit_list[0] if benefit_list else "待补充"
            data["benefit_2"] = benefit_list[1] if len(benefit_list) > 1 else "待补充"
            data["benefit_3"] = benefit_list[2] if len(benefit_list) > 2 else "待补充"
        else:
            data["highlight_1"] = highlight_list[0] if highlight_list else "待补充"
            data["highlight_2"] = highlight_list[1] if len(highlight_list) > 1 else "待补充"
            data["highlight_3"] = highlight_list[2] if len(highlight_list) > 2 else "待补充"
            data["benefit_1"] = benefit_list[0] if benefit_list else "待补充"
            data["benefit_2"] = benefit_list[1] if len(benefit_list) > 1 else "待补充"
            data["benefit_3"] = benefit_list[2] if len(benefit_list) > 2 else "待补充"

        # 修正typo
        if "trainer" in data:
            data["traner"] = data["trainer"]
        else:
            data["traner"] = data.get("trainer", "待填写")

        return data

    def _fill_template(self, template, data):
        """填充模板"""
        content = template

        # 替换所有占位符
        for key, value in data.items():
            if isinstance(value, str):
                # 处理布尔值
                if value.lower() in ['true', 'false', '是', '否']:
                    pass
                placeholder = "{" + key + "}"
                content = content.replace(placeholder, value)

        # 清理未替换的占位符
        import re
        content = re.sub(r'\{[^}]+\}', '', content)

        # 清理多余空行
        lines = content.split('\n')
        cleaned_lines = []
        prev_empty = False
        for line in lines:
            is_empty = not line.strip()
            if is_empty:
                if not prev_empty:
                    cleaned_lines.append(line)
                prev_empty = True
            else:
                cleaned_lines.append(line)
                prev_empty = False

        return '\n'.join(cleaned_lines).strip()

    def save_announcement(self, title, announcement_type, style, content):
        """保存文案到历史"""
        history = self.load_history()

        announcement = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S"),
            "title": title,
            "type": announcement_type,
            "style": style,
            "content": content,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        history.insert(0, announcement)

        # 只保留最近100条
        if len(history) > 100:
            history = history[:100]

        self.save_history(history)
        return announcement

    def delete_announcement(self, announcement_id):
        """删除文案"""
        history = self.load_history()
        history = [a for a in history if a.get("id") != announcement_id]
        return self.save_history(history)

    def get_announcement(self, announcement_id):
        """获取单条文案"""
        history = self.load_history()
        for a in history:
            if a.get("id") == announcement_id:
                return a
        return None

    def inject_demo_data(self):
        """注入演示数据"""
        history = self.load_history()

        # 检查是否已有演示数据
        existing_ids = [a.get("id") for a in history]
        demo_ids = [d["id"] for d in DEMO_ANNOUNCEMENTS]

        # 如果演示数据已存在，不重复添加
        if any(did in existing_ids for did in demo_ids):
            return False, "演示数据已存在"

        # 添加演示数据
        for demo in DEMO_ANNOUNCEMENTS:
            history.insert(0, demo)

        self.save_history(history)
        return True, f"成功注入 {len(DEMO_ANNOUNCEMENTS)} 条演示数据"

    def export_to_markdown(self, content, filename="announcement.md"):
        """导出为Markdown"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            return True, filename
        except Exception as e:
            return False, str(e)

    def export_to_html(self, content, title="培训通知", filename="announcement.html"):
        """导出为HTML"""
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: "Microsoft YaHei", "PingFang SC", sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            line-height: 1.8;
            color: #333;
        }}
        .content {{
            white-space: pre-wrap;
            background: #f9f9f9;
            padding: 30px;
            border-radius: 8px;
            border: 1px solid #eee;
        }}
        @media print {{
            body {{ margin: 0; padding: 20px; }}
            .content {{ border: none; background: white; }}
        }}
    </style>
</head>
<body>
    <div class="content">{content}</div>
</body>
</html>"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_content)
            return True, filename
        except Exception as e:
            return False, str(e)

    def export_to_txt(self, content, filename="announcement.txt"):
        """导出为纯文本"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            return True, filename
        except Exception as e:
            return False, str(e)
