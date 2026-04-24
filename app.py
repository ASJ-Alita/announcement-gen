#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
培训通知/文案生成器 - GUI主程序
支持多种文案类型生成、模板管理、历史记录
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import os
from generator import AnnouncementGenerator
from config import ANNOUNCEMENT_TYPES, STYLE_TYPES, TRAINING_TYPES


class AnnouncementApp:
    """文案生成器应用主类"""

    def __init__(self, root):
        """初始化应用"""
        self.root = root
        self.root.title("课程通知/文案生成器 v1.0")
        self.root.geometry("1100x750")
        self.root.minsize(900, 600)

        # 初始化生成器
        self.generator = AnnouncementGenerator()

        # 当前生成的内容
        self.current_content = None
        self.current_type = None
        self.current_style = None

        # 创建界面
        self.create_ui()

        # 加载历史记录
        self.refresh_history()

    def create_ui(self):
        """创建界面"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 创建Notebook（标签页）
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # 创建各个Tab
        self.create_generate_tab()
        self.create_history_tab()

        # 创建底部按钮栏
        self.create_bottom_bar(main_frame)

    def create_generate_tab(self):
        """创建文案生成Tab"""
        self.generate_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.generate_frame, text="✨ 生成文案")

        # 左侧：输入表单
        left_frame = ttk.Frame(self.generate_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # 文案类型选择
        type_frame = ttk.LabelFrame(left_frame, text="📝 文案类型", padding="10")
        type_frame.pack(fill=tk.X, pady=(0, 10))

        self.type_var = tk.StringVar(value="培训通知")
        type_combo = ttk.Combobox(type_frame, textvariable=self.type_var,
                                   values=ANNOUNCEMENT_TYPES,
                                   state="readonly", font=("Microsoft YaHei", 10))
        type_combo.pack(fill=tk.X)
        type_combo.bind("<<ComboboxSelected>>", self.on_type_changed)

        # 样式选择
        style_frame = ttk.LabelFrame(left_frame, text="🎨 样式风格", padding="10")
        style_frame.pack(fill=tk.X, pady=(0, 10))

        self.style_var = tk.StringVar(value="正式商务")
        style_combo = ttk.Combobox(style_frame, textvariable=self.style_var,
                                    values=[s[0] for s in STYLE_TYPES],
                                    state="readonly", font=("Microsoft YaHei", 10))
        style_combo.pack(fill=tk.X)

        # 课程信息表单
        form_frame = ttk.LabelFrame(left_frame, text="📋 课程信息", padding="10")
        form_frame.pack(fill=tk.BOTH, expand=True)

        # 创建表单字段
        fields = [
            ("课程名称:", "course_name"),
            ("课程类型:", "course_type"),
            ("讲师姓名:", "trainer"),
            ("讲师头衔:", "trainer_title"),
            ("培训日期:", "training_date"),
            ("培训时间:", "training_time"),
            ("培训地点:", "location"),
            ("目标学员:", "target_audience"),
        ]

        self.form_vars = {}
        for i, (label, key) in enumerate(fields):
            ttk.Label(form_frame, text=label).grid(row=i, column=0, sticky=tk.W, pady=5)
            var = tk.StringVar()
            self.form_vars[key] = var
            ttk.Entry(form_frame, textvariable=var, width=35).grid(row=i, column=1, pady=5, padx=(5, 0))

        # 课程亮点（多行）
        ttk.Label(form_frame, text="课程亮点:").grid(row=len(fields), column=0, sticky=tk.NW, pady=5)
        self.highlights_text = scrolledtext.ScrolledText(form_frame, width=35, height=4,
                                                          font=("Microsoft YaHei", 9))
        self.highlights_text.grid(row=len(fields), column=1, pady=5, padx=(5, 0))

        # 课程收益（多行）
        row = len(fields) + 1
        ttk.Label(form_frame, text="课程收益:").grid(row=row, column=0, sticky=tk.NW, pady=5)
        self.benefits_text = scrolledtext.ScrolledText(form_frame, width=35, height=4,
                                                        font=("Microsoft YaHei", 9))
        self.benefits_text.grid(row=row, column=1, pady=5, padx=(5, 0))

        # 其他信息
        row += 2
        other_fields = [
            ("人数上限:", "max_participants"),
            ("报名截止:", "registration_deadline"),
            ("联系人员:", "contact_person"),
            ("联系电话:", "contact_phone"),
            ("报名链接:", "registration_url"),
        ]
        for j, (label, key) in enumerate(other_fields):
            ttk.Label(form_frame, text=label).grid(row=row+j, column=0, sticky=tk.W, pady=5)
            var = tk.StringVar()
            self.form_vars[key] = var
            ttk.Entry(form_frame, textvariable=var, width=35).grid(row=row+j, column=1, pady=5, padx=(5, 0))

        # 生成按钮
        btn_frame = ttk.Frame(left_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Button(btn_frame, text="🎯 生成文案", command=self.generate_content,
                   style="Accent.TButton").pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 右侧：预览区
        right_frame = ttk.Frame(self.generate_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        preview_frame = ttk.LabelFrame(right_frame, text="📄 预览区", padding="10")
        preview_frame.pack(fill=tk.BOTH, expand=True)

        self.preview_text = scrolledtext.ScrolledText(preview_frame, width=50, height=30,
                                                        font=("Microsoft YaHei", 10))
        self.preview_text.pack(fill=tk.BOTH, expand=True)

        # 操作按钮
        action_frame = ttk.Frame(right_frame)
        action_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Button(action_frame, text="📋 复制到剪贴板", command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(action_frame, text="💾 保存到历史", command=self.save_to_history).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(action_frame, text="📁 导出MD", command=self.export_markdown).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(action_frame, text="🌐 导出HTML", command=self.export_html).pack(side=tk.LEFT)

    def create_history_tab(self):
        """创建历史记录Tab"""
        self.history_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.history_frame, text="📚 历史记录")

        # 搜索框
        search_frame = ttk.Frame(self.history_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(search_frame, text="🔍 搜索:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        search_entry.bind("<KeyRelease>", lambda e: self.refresh_history())

        # 筛选类型
        ttk.Label(search_frame, text="类型:").pack(side=tk.LEFT, padx=(20, 5))
        self.filter_type_var = tk.StringVar(value="全部")
        filter_combo = ttk.Combobox(search_frame, textvariable=self.filter_type_var,
                                     values=["全部"] + ANNOUNCEMENT_TYPES,
                                     state="readonly", width=12)
        filter_combo.pack(side=tk.LEFT)
        filter_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh_history())

        # 历史列表区域
        list_frame = ttk.Frame(self.history_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)

        # 创建Treeview
        columns = ("title", "type", "style", "created_at")
        self.history_tree = ttk.Treeview(list_frame, columns=columns, show="headings",
                                          height=20)

        self.history_tree.heading("title", text="标题")
        self.history_tree.heading("type", text="类型")
        self.history_tree.heading("style", text="样式")
        self.history_tree.heading("created_at", text="创建时间")

        self.history_tree.column("title", width=300)
        self.history_tree.column("type", width=100)
        self.history_tree.column("style", width=100)
        self.history_tree.column("created_at", width=150)

        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)

        self.history_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # 绑定双击事件
        self.history_tree.bind("<Double-1>", lambda e: self.view_history_detail())

        # 操作按钮
        btn_frame = ttk.Frame(self.history_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Button(btn_frame, text="👁 查看详情", command=self.view_history_detail).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="📋 复制内容", command=self.copy_history_content).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="🗑 删除", command=self.delete_history).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="🔄 刷新", command=self.refresh_history).pack(side=tk.LEFT)

        ttk.Button(btn_frame, text="📊 演示数据", command=self.inject_demo).pack(side=tk.RIGHT)

    def create_bottom_bar(self, parent):
        """创建底部状态栏"""
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(parent, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(fill=tk.X)

    def on_type_changed(self, event=None):
        """文案类型改变时的处理"""
        announcement_type = self.type_var.get()

        # 更新课程类型默认值
        type_mapping = {
            "培训通知": "技能提升培训",
            "邀请函": "领导力培训",
            "招募文案": "新员工培训",
            "课程介绍": "通用素质培训",
            "温馨提示": "通用素质培训",
            "感谢信": "通用素质培训"
        }
        if announcement_type in type_mapping:
            self.form_vars["course_type"].set(type_mapping[announcement_type])

    def generate_content(self):
        """生成文案"""
        try:
            announcement_type = self.type_var.get()
            style = self.style_var.get()

            # 收集表单数据
            form_data = {}
            for key, var in self.form_vars.items():
                form_data[key] = var.get()

            form_data["announcement_type"] = announcement_type
            form_data["course_highlights"] = self.highlights_text.get("1.0", tk.END).strip()
            form_data["course_benefits"] = self.benefits_text.get("1.0", tk.END).strip()

            # 生成文案
            content = self.generator.generate(announcement_type, style, form_data)

            # 显示预览
            self.preview_text.delete("1.0", tk.END)
            self.preview_text.insert("1.0", content)

            # 保存当前内容
            self.current_content = content
            self.current_type = announcement_type
            self.current_style = style

            self.status_var.set(f"✅ 已生成 {announcement_type} ({style})")
            messagebox.showinfo("成功", f"已生成 {announcement_type}！")

        except Exception as e:
            messagebox.showerror("错误", f"生成失败: {str(e)}")

    def copy_to_clipboard(self):
        """复制到剪贴板"""
        if not self.current_content:
            messagebox.showwarning("提示", "请先生成文案！")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(self.current_content)
        self.status_var.set("✅ 已复制到剪贴板")
        messagebox.showinfo("成功", "已复制到剪贴板！")

    def save_to_history(self):
        """保存到历史"""
        if not self.current_content:
            messagebox.showwarning("提示", "请先生成文案！")
            return

        # 获取标题
        title = self.form_vars.get("course_name", tk.StringVar()).get() or "未命名文案"
        if not title or title == "未命名文案":
            title = f"{self.current_type} - {self.current_style}"

        # 保存
        announcement = self.generator.save_announcement(
            title, self.current_type, self.current_style, self.current_content
        )

        self.refresh_history()
        self.status_var.set("✅ 已保存到历史记录")
        messagebox.showinfo("成功", "已保存到历史记录！")

    def export_markdown(self):
        """导出Markdown"""
        if not self.current_content:
            messagebox.showwarning("提示", "请先生成文案！")
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".md",
            filetypes=[("Markdown文件", "*.md"), ("所有文件", "*.*")],
            initialfile="培训通知.md"
        )

        if filename:
            success, result = self.generator.export_to_markdown(self.current_content, filename)
            if success:
                self.status_var.set(f"✅ 已导出: {result}")
                messagebox.showinfo("成功", f"已导出到: {result}")
            else:
                messagebox.showerror("错误", f"导出失败: {result}")

    def export_html(self):
        """导出HTML"""
        if not self.current_content:
            messagebox.showwarning("提示", "请先生成文案！")
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML文件", "*.html"), ("所有文件", "*.*")],
            initialfile="培训通知.html"
        )

        if filename:
            title = self.form_vars.get("course_name", tk.StringVar()).get() or "培训通知"
            success, result = self.generator.export_to_html(self.current_content, title, filename)
            if success:
                self.status_var.set(f"✅ 已导出: {result}")
                messagebox.showinfo("成功", f"已导出到: {result}")
            else:
                messagebox.showerror("错误", f"导出失败: {result}")

    def refresh_history(self):
        """刷新历史记录"""
        # 清空现有内容
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        # 加载历史记录
        history = self.generator.load_history()

        # 筛选
        search_text = self.search_var.get().lower()
        filter_type = self.filter_type_var.get()

        for item in history:
            # 搜索筛选
            if search_text and search_text not in item.get("title", "").lower():
                continue
            # 类型筛选
            if filter_type != "全部" and item.get("type") != filter_type:
                continue

            self.history_tree.insert("", 0, values=(
                item.get("title", ""),
                item.get("type", ""),
                item.get("style", ""),
                item.get("created_at", "")
            ), tags=(item.get("id"),))

        self.status_var.set(f"📚 历史记录: {len(history)} 条")

    def view_history_detail(self):
        """查看历史详情"""
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请选择一条记录！")
            return

        # 获取选中的标题
        item = self.history_tree.item(selection[0])
        values = item.get("values", [])

        # 从历史记录中查找
        history = self.generator.load_history()
        for record in history:
            if record.get("title") == values[0] and record.get("created_at") == values[3]:
                # 创建详情窗口
                self.show_detail_window(record)
                return

    def show_detail_window(self, record):
        """显示详情窗口"""
        detail_win = tk.Toplevel(self.root)
        detail_win.title(f"📋 {record.get('title', '文案详情')}")
        detail_win.geometry("700x600")

        # 创建详情内容
        detail_frame = ttk.Frame(detail_win, padding="10")
        detail_frame.pack(fill=tk.BOTH, expand=True)

        # 元信息
        meta_frame = ttk.LabelFrame(detail_frame, text="📋 基本信息", padding="10")
        meta_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(meta_frame, text=f"标题: {record.get('title', '')}").pack(anchor=tk.W)
        ttk.Label(meta_frame, text=f"类型: {record.get('type', '')}").pack(anchor=tk.W)
        ttk.Label(meta_frame, text=f"样式: {record.get('style', '')}").pack(anchor=tk.W)
        ttk.Label(meta_frame, text=f"创建时间: {record.get('created_at', '')}").pack(anchor=tk.W)

        # 内容
        content_frame = ttk.LabelFrame(detail_frame, text="📄 文案内容", padding="10")
        content_frame.pack(fill=tk.BOTH, expand=True)

        content_text = scrolledtext.ScrolledText(content_frame, font=("Microsoft YaHei", 10))
        content_text.pack(fill=tk.BOTH, expand=True)
        content_text.insert("1.0", record.get("content", ""))
        content_text.config(state="disabled")

        # 操作按钮
        btn_frame = ttk.Frame(detail_win)
        btn_frame.pack(fill=tk.X, pady=10)

        ttk.Button(btn_frame, text="📋 复制内容", command=lambda: self._copy_text(record.get("content", ""))).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🗑 删除", command=lambda: self._delete_and_close(record.get("id"), detail_win)).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="✖ 关闭", command=detail_win.destroy).pack(side=tk.RIGHT, padx=5)

    def _copy_text(self, text):
        """复制文本"""
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("成功", "已复制到剪贴板！")

    def _delete_and_close(self, record_id, window):
        """删除并关闭窗口"""
        if messagebox.askyesno("确认", "确定要删除这条记录吗？"):
            self.generator.delete_announcement(record_id)
            self.refresh_history()
            window.destroy()
            messagebox.showinfo("成功", "已删除！")

    def copy_history_content(self):
        """复制历史内容"""
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请选择一条记录！")
            return

        item = self.history_tree.item(selection[0])
        values = item.get("values", [])

        # 从历史记录中查找
        history = self.generator.load_history()
        for record in history:
            if record.get("title") == values[0] and record.get("created_at") == values[3]:
                self._copy_text(record.get("content", ""))
                return

    def delete_history(self):
        """删除历史记录"""
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请选择一条记录！")
            return

        if not messagebox.askyesno("确认", "确定要删除选中的记录吗？"):
            return

        item = self.history_tree.item(selection[0])
        values = item.get("values", [])

        # 从历史记录中查找并删除
        history = self.generator.load_history()
        for record in history:
            if record.get("title") == values[0] and record.get("created_at") == values[3]:
                self.generator.delete_announcement(record.get("id"))
                break

        self.refresh_history()
        self.status_var.set("✅ 已删除记录")
        messagebox.showinfo("成功", "已删除！")

    def inject_demo(self):
        """注入演示数据"""
        success, msg = self.generator.inject_demo_data()
        if success:
            self.refresh_history()
            messagebox.showinfo("成功", msg)
        else:
            messagebox.showinfo("提示", msg)


def main():
    """主函数"""
    root = tk.Tk()

    # 设置样式
    style = ttk.Style()
    style.theme_use("clam")

    # 配置颜色
    root.configure(bg="#f5f5f5")

    # 创建应用
    app = AnnouncementApp(root)

    # 运行
    root.mainloop()


if __name__ == "__main__":
    main()
