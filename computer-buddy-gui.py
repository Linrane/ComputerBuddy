import tkinter as tk
from tkinter import ttk, messagebox
import os
import subprocess
import sys

class ComputerBuddyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("电脑小助手 - Computer Buddy")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        # self.root.iconbitmap(default="computer-buddy.ico")
        
        # 设置主题
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # 配置颜色 - 现代化主题
        self.style.configure(
            "TFrame",
            background="#f8f9fa"
        )
        self.style.configure(
            "TLabel",
            background="#f8f9fa",
            font=("SimHei", 10)
        )
        self.style.configure(
            "TButton",
            font=("SimHei", 10),
            padding=5,
            relief=tk.FLAT
        )
        self.style.map(
            "TButton",
            foreground=[('active', '#ffffff')],
            background=[('active', '#007bff')]
        )
        self.style.configure(
            "TNotebook",
            background="#f8f9fa"
        )
        self.style.configure(
            "TNotebook.Tab",
            font=("SimHei", 10),
            padding=[10, 5],
            background="#e9ecef",
            foreground="#495057"
        )
        self.style.map(
            "TNotebook.Tab",
            background=[('selected', '#ffffff')],
            foreground=[('selected', '#007bff')]
        )
        self.style.configure(
            "Horizontal.TProgressbar",
            troughcolor="#e9ecef",
            background="#007bff"
        )
        
        # 存储进度条变量
        self.progress_vars = []
        self.total_var = tk.DoubleVar(value=0)
        self.total_percent_label = None
        
        # 创建主框架
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 创建标题
        self.title_label = ttk.Label(
            self.main_frame,
            text="🖥️ 电脑小助手 - Computer Buddy",
            font=("SimHei", 24, "bold"),
            foreground="#007bff"
        )
        self.title_label.pack(pady=20)
        
        self.subtitle_label = ttk.Label(
            self.main_frame,
            text="专为电脑新手设计的学习工具",
            font=("SimHei", 14),
            foreground="#6c757d"
        )
        self.subtitle_label.pack(pady=10)
        
        # 创建导航按钮框架
        self.nav_frame = ttk.Frame(self.main_frame)
        self.nav_frame.pack(fill=tk.X, pady=20)
        
        # 创建导航按钮容器，确保按钮对齐
        nav_buttons = ttk.Frame(self.nav_frame)
        nav_buttons.pack(anchor=tk.CENTER)
        
        # 创建导航按钮
        button_width = 16
        
        # 确保按钮样式一致，文字居中
        self.style.configure(
            "Nav.TButton",
            font=("SimHei", 10),
            padding=10,
            width=button_width,
            anchor=tk.CENTER,
            background="#e9ecef",
            foreground="#495057"
        )
        self.style.map(
            "Nav.TButton",
            background=[('active', '#007bff')],
            foreground=[('active', '#ffffff')]
        )
        
        self.basics_button = ttk.Button(
            nav_buttons,
            text="💻 电脑基础知识",
            command=self.show_basics,
            style="Nav.TButton"
        )
        self.basics_button.pack(side=tk.LEFT, padx=10)
        
        self.operations_button = ttk.Button(
            nav_buttons,
            text="⌨️ 操作指南",
            command=self.show_operations,
            style="Nav.TButton"
        )
        self.operations_button.pack(side=tk.LEFT, padx=10)
        
        self.tools_button = ttk.Button(
            nav_buttons,
            text="🛠️ 系统工具",
            command=self.show_tools,
            style="Nav.TButton"
        )
        self.tools_button.pack(side=tk.LEFT, padx=10)
        
        self.learning_button = ttk.Button(
            nav_buttons,
            text="🎯 交互式学习",
            command=self.show_interactive_learning,
            style="Nav.TButton"
        )
        self.learning_button.pack(side=tk.LEFT, padx=10)
        
        self.progress_button = ttk.Button(
            nav_buttons,
            text="📊 学习进度",
            command=self.show_progress,
            style="Nav.TButton"
        )
        self.progress_button.pack(side=tk.LEFT, padx=10)
        
        self.about_button = ttk.Button(
            nav_buttons,
            text="ℹ️ 关于软件",
            command=self.show_about,
            style="Nav.TButton"
        )
        self.about_button.pack(side=tk.LEFT, padx=10)
        
        # 创建内容显示区域
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # 初始显示欢迎界面
        self.show_welcome()
        
    def show_welcome(self):
        """显示欢迎界面"""
        self.clear_content()
        
        welcome_frame = ttk.Frame(self.content_frame)
        welcome_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        welcome_title = ttk.Label(
            welcome_frame,
            text="欢迎使用电脑小助手！",
            font=("SimHei", 20, "bold"),
            foreground="#3366cc"
        )
        welcome_title.pack(pady=30)
        
        welcome_text = ttk.Label(
            welcome_frame,
            text="电脑小助手是一款专为电脑新手设计的学习工具，\n"
            "帮助您快速上手电脑操作，了解电脑基础知识。\n\n"
            "通过本软件，您可以：\n"
            "• 学习电脑基础知识\n"
            "• 掌握电脑操作技巧\n"
            "• 使用系统工具\n"
            "• 参与交互式学习\n"
            "• 跟踪学习进度\n\n"
            "请选择左侧导航按钮开始您的学习之旅！",
            font=("SimHei", 12),
            foreground="#333333",
            justify=tk.LEFT
        )
        welcome_text.pack(pady=20, anchor=tk.CENTER)
        
        start_button = ttk.Button(
            welcome_frame,
            text="开始学习",
            command=self.show_basics,
            width=15
        )
        start_button.pack(pady=30)
    
    def show_basics(self):
        """显示电脑基础知识"""
        self.clear_content()
        
        basics_frame = ttk.LabelFrame(self.content_frame, text="电脑基础知识", padding=20)
        basics_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建选项卡
        tab_control = ttk.Notebook(basics_frame)
        tab_control.pack(fill=tk.BOTH, expand=True)
        
        # 硬件组成选项卡
        hardware_tab = ttk.Frame(tab_control)
        tab_control.add(hardware_tab, text="硬件组成")
        
        hardware_text = (
            "1. 中央处理器 (CPU)：电脑的大脑，负责计算和处理数据\n"
            "   • 核心数：影响多任务处理能力\n"
            "   • 主频：影响运算速度\n\n"
            "2. 内存 (RAM)：临时存储数据的地方，速度很快\n"
            "   • 容量：影响可同时运行的程序数量\n"
            "   • 频率：影响数据传输速度\n\n"
            "3. 硬盘 (HDD/SSD)：长期存储数据的地方\n"
            "   • HDD：机械硬盘，容量大，速度较慢\n"
            "   • SSD：固态硬盘，速度快，价格较高\n\n"
            "4. 显卡 (GPU)：负责处理图像和显示\n"
            "   • 集成显卡：功耗低，性能一般\n"
            "   • 独立显卡：性能强，适合游戏和设计\n\n"
            "5. 主板：连接所有硬件的电路板\n"
            "   • 芯片组：决定支持的CPU和内存\n"
            "   • 扩展槽：用于添加独立显卡等设备\n\n"
            "6. 电源：为电脑提供电力\n"
            "   • 功率：需满足所有硬件的用电需求\n"
            "   • 认证：80PLUS认证表示能效高\n\n"
            "7. 显示器：显示图像的设备\n"
            "   • 分辨率：影响图像清晰度\n"
            "   • 刷新率：影响画面流畅度\n\n"
            "8. 键盘鼠标：输入设备\n"
            "   • 键盘：有机械键盘和薄膜键盘\n"
            "   • 鼠标：有有线和无线之分"
        )
        
        # 创建滚动框架
        hardware_scroll_frame = self.create_scrollable_frame(hardware_tab)
        
        hardware_label = ttk.Label(
            hardware_scroll_frame,
            text=hardware_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        hardware_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 软件分类选项卡
        software_tab = ttk.Frame(tab_control)
        tab_control.add(software_tab, text="软件分类")
        
        software_text = (
            "1. 操作系统：管理电脑硬件和软件资源\n"
            "   • Windows：最流行的个人电脑操作系统\n"
            "   • macOS：苹果电脑专用操作系统\n"
            "   • Linux：开源操作系统，安全性高\n\n"
            "2. 应用程序：为特定目的开发的软件\n"
            "   • 办公软件：如Microsoft Office、WPS\n"
            "   • 浏览器：如Chrome、Edge、Firefox\n"
            "   • 图像处理：如Photoshop、GIMP\n"
            "   • 视频播放：如PotPlayer、VLC\n"
            "   • 游戏：各种娱乐游戏\n\n"
            "3. 系统工具：维护和管理电脑的软件\n"
            "   • 文件管理器：管理文件和文件夹\n"
            "   • 任务管理器：查看和管理运行中的程序\n"
            "   • 磁盘清理：清理垃圾文件\n"
            "   • 防病毒软件：保护电脑安全\n\n"
            "4. 驱动程序：使硬件正常工作的软件\n"
            "   • 显卡驱动：优化显示效果\n"
            "   • 声卡驱动：保证声音正常\n"
            "   • 网卡驱动：确保网络连接"
        )
        
        # 创建滚动框架
        software_scroll_frame = self.create_scrollable_frame(software_tab)
        
        software_label = ttk.Label(
            software_scroll_frame,
            text=software_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        software_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 文件系统选项卡
        filesystem_tab = ttk.Frame(tab_control)
        tab_control.add(filesystem_tab, text="文件系统")
        
        filesystem_text = (
            "1. 文件：存储数据的基本单位\n"
            "   • 文本文件：.txt、.docx\n"
            "   • 图像文件：.jpg、.png、.gif\n"
            "   • 视频文件：.mp4、.avi、.mov\n"
            "   • 可执行文件：.exe（Windows）\n\n"
            "2. 文件夹：组织文件的容器\n"
            "   • 可以嵌套创建子文件夹\n"
            "   • 可以重命名和移动\n\n"
            "3. 文件扩展名：标识文件类型\n"
            "   • 通常由点号后跟3-4个字符组成\n"
            "   • 决定了打开文件的默认程序\n\n"
            "4. 路径：文件在电脑中的位置\n"
            "   • 绝对路径：从根目录开始的完整路径\n"
            "   • 相对路径：相对于当前位置的路径\n\n"
            "5. 文件操作：\n"
            "   • 复制：创建文件的副本\n"
            "   • 剪切：移动文件到新位置\n"
            "   • 删除：将文件移到回收站\n"
            "   • 重命名：更改文件名称"
        )
        
        # 创建滚动框架
        filesystem_scroll_frame = self.create_scrollable_frame(filesystem_tab)
        
        filesystem_label = ttk.Label(
            filesystem_scroll_frame,
            text=filesystem_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        filesystem_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 电脑安全选项卡
        security_tab = ttk.Frame(tab_control)
        tab_control.add(security_tab, text="电脑安全")
        
        security_text = (
            "1. 病毒和恶意软件防护\n"
            "   • 安装正规防病毒软件\n"
            "   • 定期更新病毒库\n"
            "   • 不下载来源不明的文件\n\n"
            "2. 密码安全\n"
            "   • 使用强密码（包含字母、数字、符号）\n"
            "   • 不同账户使用不同密码\n"
            "   • 定期更换密码\n"
            "   • 考虑使用密码管理器\n\n"
            "3. 网络安全\n"
            "   • 不随意连接公共WiFi\n"
            "   • 查看网站是否使用HTTPS加密\n"
            "   • 不点击可疑链接\n"
            "   • 开启防火墙\n\n"
            "4. 数据备份\n"
            "   • 定期备份重要文件\n"
            "   • 使用外部硬盘或云存储\n"
            "   • 采用3-2-1备份策略：3份备份，2种不同媒介，1份异地存储\n\n"
            "5. 系统安全\n"
            "   • 定期更新操作系统\n"
            "   • 关闭不必要的服务和端口\n"
            "   • 启用用户账户控制（UAC）"
        )
        
        # 创建滚动框架
        security_scroll_frame = self.create_scrollable_frame(security_tab)
        
        security_label = ttk.Label(
            security_scroll_frame,
            text=security_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        security_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 网络基础选项卡
        network_tab = ttk.Frame(tab_control)
        tab_control.add(network_tab, text="网络基础")
        
        network_text = (
            "1. 网络类型\n"
            "   • 局域网（LAN）：小范围内的网络\n"
            "   • 广域网（WAN）：覆盖大范围的网络，如互联网\n"
            "   • 无线网络（WiFi）：通过无线电波传输数据\n\n"
            "2. IP地址：网络中设备的唯一标识\n"
            "   • IPv4：由4组数字组成，如192.168.1.1\n"
            "   • IPv6：由8组十六进制数组成，解决IPv4地址不足问题\n\n"
            "3. 路由器：连接多个网络的设备\n"
            "   • 负责数据包的转发\n"
            "   • 通常用于家庭网络的中心设备\n\n"
            "4. 常用网络术语\n"
            "   • 带宽：网络传输数据的能力\n"
            "   • 延迟：数据传输的时间\n"
            "   • 路由器：连接多个网络的设备\n"
            "   • 调制解调器：将数字信号转换为模拟信号\n\n"
            "5. 互联网服务\n"
            "   • HTTP/HTTPS：网页传输协议\n"
            "   • FTP：文件传输协议\n"
            "   • 电子邮件：通过网络发送邮件\n"
            "   • 云存储：在远程服务器上存储数据"
        )
        
        # 创建滚动框架
        network_scroll_frame = self.create_scrollable_frame(network_tab)
        
        network_label = ttk.Label(
            network_scroll_frame,
            text=network_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        network_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 故障排除选项卡
        troubleshooting_tab = ttk.Frame(tab_control)
        tab_control.add(troubleshooting_tab, text="故障排除")
        
        troubleshooting_text = (
            "1. 常见电脑故障及解决方法\n"
            "   • 电脑无法启动：检查电源、内存连接\n"
            "   • 蓝屏错误：检查硬件驱动、系统文件\n"
            "   • 电脑运行缓慢：清理垃圾文件、增加内存\n"
            "   • 无法连接网络：重启路由器、检查网线连接\n\n"
            "2. 系统恢复\n"
            "   • 系统还原：恢复到之前的正常状态\n"
            "   • 安全模式：在最小驱动模式下启动\n"
            "   • 重装系统：彻底解决系统问题\n\n"
            "3. 数据恢复\n"
            "   • 从回收站恢复：简单删除的文件\n"
            "   • 使用数据恢复软件：误删或格式化的文件\n"
            "   • 专业数据恢复：严重故障的数据恢复\n\n"
            "4. 预防措施\n"
            "   • 定期清理灰尘：防止硬件过热\n"
            "   • 正确关机：避免强制关机损坏系统\n"
            "   • 避免液体接触：防止短路\n"
            "   • 使用稳压电源：保护硬件免受电压波动影响"
        )
        
        # 创建滚动框架
        troubleshooting_scroll_frame = self.create_scrollable_frame(troubleshooting_tab)
        
        troubleshooting_label = ttk.Label(
            troubleshooting_scroll_frame,
            text=troubleshooting_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        troubleshooting_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def show_operations(self):
        """显示操作指南"""
        self.clear_content()
        
        operations_frame = ttk.LabelFrame(self.content_frame, text="操作指南", padding=20)
        operations_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建选项卡
        tab_control = ttk.Notebook(operations_frame)
        tab_control.pack(fill=tk.BOTH, expand=True)
        
        # 鼠标操作选项卡
        mouse_tab = ttk.Frame(tab_control)
        tab_control.add(mouse_tab, text="鼠标操作")
        
        mouse_text = (
            "1. 左键单击：选择项目\n"
            "   • 用于选择文件、文件夹、按钮等\n"
            "   • 单击一次即可完成选择\n\n"
            "2. 左键双击：打开文件或程序\n"
            "   • 快速连续单击两次\n"
            "   • 用于打开文件、启动程序\n\n"
            "3. 右键单击：显示快捷菜单\n"
            "   • 会弹出包含常用操作的菜单\n"
            "   • 可用于复制、粘贴、删除等操作\n\n"
            "4. 滚轮：滚动页面\n"
            "   • 向上滚动：页面向上移动\n"
            "   • 向下滚动：页面向下移动\n"
            "   • 按住Ctrl键滚动：缩放页面\n\n"
            "5. 拖动：移动文件或调整窗口大小\n"
            "   • 按住左键不放并移动鼠标\n"
            "   • 可用于移动文件、调整窗口大小\n\n"
            "6. 右键拖动：特殊拖动操作\n"
            "   • 释放后会弹出菜单选择操作类型\n"
            "   • 可用于复制、移动、创建快捷方式"
        )
        
        # 创建滚动框架
        mouse_scroll_frame = self.create_scrollable_frame(mouse_tab)
        
        mouse_label = ttk.Label(
            mouse_scroll_frame,
            text=mouse_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        mouse_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 键盘操作选项卡
        keyboard_tab = ttk.Frame(tab_control)
        tab_control.add(keyboard_tab, text="键盘操作")
        
        keyboard_text = (
            "1. 打字键：输入文字\n"
            "   • 字母键：输入大小写字母\n"
            "   • 数字键：输入数字\n"
            "   • 符号键：输入标点符号和特殊符号\n\n"
            "2. 功能键 (F1-F12)：执行特定功能\n"
            "   • F1：帮助\n"
            "   • F2：重命名\n"
            "   • F3：搜索\n"
            "   • F4：打开地址栏下拉菜单\n"
            "   • F5：刷新\n"
            "   • F11：全屏切换\n\n"
            "3. 控制键 (Ctrl、Alt、Shift)：组合使用\n"
            "   • Ctrl：控制键，与其他键组合使用\n"
            "   • Alt：交替键，与其他键组合使用\n"
            "   • Shift：上档键，用于输入大写字母或特殊符号\n\n"
            "4. 方向键：移动光标或选择\n"
            "   • ↑：向上移动\n"
            "   • ↓：向下移动\n"
            "   • ←：向左移动\n"
            "   • →：向右移动\n\n"
            "5. 其他常用键：\n"
            "   • Enter键：确认或执行\n"
            "   • Backspace键：删除前一个字符\n"
            "   • Delete键：删除后一个字符\n"
            "   • Home键：移到行首或页首\n"
            "   • End键：移到行尾或页尾\n"
            "   • Page Up键：向上翻页\n"
            "   • Page Down键：向下翻页"
        )
        
        # 创建滚动框架
        keyboard_scroll_frame = self.create_scrollable_frame(keyboard_tab)
        
        keyboard_label = ttk.Label(
            keyboard_scroll_frame,
            text=keyboard_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        keyboard_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 快捷键选项卡
        shortcuts_tab = ttk.Frame(tab_control)
        tab_control.add(shortcuts_tab, text="常用快捷键")
        
        shortcuts_text = (
            "1. 通用快捷键：\n"
            "   • Ctrl+C：复制\n"
            "   • Ctrl+V：粘贴\n"
            "   • Ctrl+X：剪切\n"
            "   • Ctrl+Z：撤销\n"
            "   • Ctrl+Y：重做\n"
            "   • Ctrl+S：保存\n"
            "   • Ctrl+A：全选\n"
            "   • Ctrl+F：查找\n"
            "   • Ctrl+P：打印\n\n"
            "2. 窗口操作快捷键：\n"
            "   • Alt+Tab：切换窗口\n"
            "   • Win+D：显示桌面\n"
            "   • Win+E：打开文件资源管理器\n"
            "   • Win+L：锁定电脑\n"
            "   • Win+R：打开运行对话框\n"
            "   • Ctrl+Alt+Delete：任务管理器\n"
            "   • Alt+F4：关闭当前窗口\n\n"
            "3. 浏览器快捷键：\n"
            "   • Ctrl+T：新建标签页\n"
            "   • Ctrl+W：关闭当前标签页\n"
            "   • Ctrl+Tab：切换标签页\n"
            "   • Ctrl+Shift+T：恢复关闭的标签页\n"
            "   • Ctrl++：放大页面\n"
            "   • Ctrl+-：缩小页面\n"
            "   • Ctrl+0：恢复默认大小"
        )
        
        # 创建滚动框架
        shortcuts_scroll_frame = self.create_scrollable_frame(shortcuts_tab)
        
        shortcuts_label = ttk.Label(
            shortcuts_scroll_frame,
            text=shortcuts_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        shortcuts_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 窗口操作选项卡
        window_tab = ttk.Frame(tab_control)
        tab_control.add(window_tab, text="窗口操作")
        
        window_text = (
            "1. 窗口基本操作：\n"
            "   • 移动窗口：拖动标题栏\n"
            "   • 调整大小：拖动窗口边缘或角\n"
            "   • 最大化：点击最大化按钮或双击标题栏\n"
            "   • 最小化：点击最小化按钮\n"
            "   • 关闭窗口：点击关闭按钮或按Alt+F4\n\n"
            "2. 窗口排列：\n"
            "   •  Win+左箭头：窗口靠左最大化\n"
            "   •  Win+右箭头：窗口靠右最大化\n"
            "   •  Win+上箭头：窗口全屏最大化\n"
            "   •  Win+下箭头：窗口还原或最小化\n\n"
            "3. 多窗口管理：\n"
            "   • Alt+Tab：切换打开的窗口\n"
            "   • Win+Tab：打开任务视图\n"
            "   • 任务栏：点击图标切换窗口\n"
            "   • 任务栏右键：显示窗口预览"
        )
        
        # 创建滚动框架
        window_scroll_frame = self.create_scrollable_frame(window_tab)
        
        window_label = ttk.Label(
            window_scroll_frame,
            text=window_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        window_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 文件操作选项卡
        file_tab = ttk.Frame(tab_control)
        tab_control.add(file_tab, text="文件操作")
        
        file_text = (
            "1. 文件选择：\n"
            "   • 单击文件：选择单个文件\n"
            "   • Ctrl+单击：选择多个不连续文件\n"
            "   • Shift+单击：选择连续文件\n"
            "   • Ctrl+A：选择所有文件\n\n"
            "2. 文件移动：\n"
            "   • 拖动文件到新位置\n"
            "   • 使用Ctrl+X剪切，Ctrl+V粘贴\n\n"
            "3. 文件复制：\n"
            "   • 按住Ctrl键拖动文件\n"
            "   • 使用Ctrl+C复制，Ctrl+V粘贴\n\n"
            "4. 文件删除：\n"
            "   • 选中文件后按Delete键\n"
            "   • 右键单击文件选择删除\n"
            "   • Shift+Delete：永久删除（不经过回收站）\n\n"
            "5. 文件重命名：\n"
            "   • 选中文件后按F2键\n"
            "   • 右键单击文件选择重命名\n"
            "   • 单击文件名两次（不是双击）"
        )
        
        # 创建滚动框架
        file_scroll_frame = self.create_scrollable_frame(file_tab)
        
        file_label = ttk.Label(
            file_scroll_frame,
            text=file_text,
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        file_label.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def show_tools(self):
        """显示系统工具"""
        self.clear_content()
        
        tools_frame = ttk.LabelFrame(self.content_frame, text="系统工具", padding=20)
        tools_frame.pack(fill=tk.BOTH, expand=True)
        
        tools_text = ttk.Label(
            tools_frame,
            text="系统工具可以帮助您查看电脑状态和执行基本操作。\n\n",
            font=("SimHei", 12),
            justify=tk.LEFT
        )
        tools_text.pack(padx=20, pady=10, anchor=tk.W)
        
        # 创建工具按钮网格
        tools_grid = ttk.Frame(tools_frame)
        tools_grid.pack(fill=tk.X, pady=20, padx=10)
        
        # 增加更多系统工具
        tool_buttons = [
            ("🔍 检查系统状态", self.check_system_status),
            ("⚡ 打开任务管理器", self.open_task_manager),
            ("📁 打开文件资源管理器", self.open_file_explorer),
            ("📝 打开记事本", self.open_notepad),
            ("🖼️ 打开画图工具", self.open_paint),
            ("🌐 打开浏览器", self.open_browser),
            ("ℹ️ 打开系统信息", self.open_system_info),
            ("⚙️ 打开控制面板", self.open_control_panel),
            ("📸 打开截图工具", self.open_snipping_tool),
            ("🎵 打开音乐播放器", self.open_music_player),
            ("� 打开视频播放器", self.open_video_player),
            ("� 打开计算器", self.open_calculator)
        ]
        
        for i, (text, command) in enumerate(tool_buttons):
            button = ttk.Button(
                tools_grid,
                text=text,
                command=command,
                width=22
            )
            button.grid(row=i//3, column=i%3, padx=12, pady=12, sticky=tk.W)
    
    def open_disk_cleanup(self):
        """打开磁盘清理"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["cleanmgr.exe"])
                messagebox.showinfo("磁盘清理", "磁盘清理已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开磁盘清理: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_system_info(self):
        """打开系统信息"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["msinfo32.exe"])
                messagebox.showinfo("系统信息", "系统信息已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开系统信息: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_control_panel(self):
        """打开控制面板"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["control.exe"])
                messagebox.showinfo("控制面板", "控制面板已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开控制面板: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_device_manager(self):
        """打开设备管理器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["devmgmt.msc"])
                messagebox.showinfo("设备管理器", "设备管理器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开设备管理器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_date_time(self):
        """打开日期时间设置"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["control.exe", "timedate.cpl"])
                messagebox.showinfo("日期时间设置", "日期时间设置已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开日期时间设置: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_snipping_tool(self):
        """打开截图工具"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["SnippingTool.exe"])
                messagebox.showinfo("截图工具", "截图工具已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开截图工具: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_music_player(self):
        """打开音乐播放器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["wmplayer.exe"])
                messagebox.showinfo("音乐播放器", "音乐播放器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开音乐播放器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_video_player(self):
        """打开视频播放器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["mplayer2.exe"])
                messagebox.showinfo("视频播放器", "视频播放器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开视频播放器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_calculator(self):
        """打开计算器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["calc.exe"])
                messagebox.showinfo("计算器", "计算器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开计算器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def show_interactive_learning(self):
        """显示交互式学习"""
        self.clear_content()
        
        learning_frame = ttk.LabelFrame(self.content_frame, text="交互式学习", padding=20)
        learning_frame.pack(fill=tk.BOTH, expand=True)
        
        learning_text = ttk.Label(
            learning_frame,
            text="通过实际练习来学习电脑操作技巧！\n\n",
            font=("SimHei", 14),
            justify=tk.LEFT,
            foreground="#495057"
        )
        learning_text.pack(padx=20, pady=10, anchor=tk.W)
        
        # 创建学习按钮网格
        learning_grid = ttk.Frame(learning_frame)
        learning_grid.pack(fill=tk.X, pady=20, padx=10)
        
        # 增加更多交互式学习内容
        learning_buttons = [
            ("🖱️ 鼠标操作练习", self.mouse_practice),
            ("⌨️ 键盘操作练习", self.keyboard_practice),
            ("📂 文件管理练习", self.file_management_practice),
            ("⚙️ 系统设置练习", self.system_settings_practice),
            ("🔍 搜索功能练习", self.search_practice),
            ("📧 电子邮件练习", self.email_practice),
            ("🌐 浏览器使用练习", self.browser_practice),
            ("🖼️ 图片查看练习", self.image_viewer_practice),
            ("📝 文档编辑练习", self.document_editing_practice),
            ("🎵 媒体播放练习", self.media_playback_practice)
        ]
        
        # 创建3列布局
        for i, (text, command) in enumerate(learning_buttons):
            button = ttk.Button(
                learning_grid,
                text=text,
                command=command,
                width=22,
                style="TButton"
            )
            button.grid(row=i//3, column=i%3, padx=12, pady=12, sticky=tk.W)
    
    def search_practice(self):
        """搜索功能练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("搜索功能练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🔍 搜索功能练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何在电脑上进行搜索\n\n"
            "练习步骤：\n"
            "1. 使用Windows搜索：点击任务栏上的搜索框\n"
            "2. 输入关键词搜索文件、应用或设置\n"
            "3. 使用文件资源管理器搜索：在文件资源管理器中\n"
            "4. 点击右上角的搜索框，输入文件名搜索\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def email_practice(self):
        """电子邮件练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("电子邮件练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="📧 电子邮件练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何使用电子邮件\n\n"
            "练习步骤：\n"
            "1. 打开浏览器，访问一个邮件服务网站（如QQ邮箱、163邮箱）\n"
            "2. 注册一个邮箱账号（如果没有）\n"
            "3. 登录邮箱，查看收件箱\n"
            "4. 尝试发送一封测试邮件\n"
            "5. 了解邮件的基本操作：发送、接收、回复、转发\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def browser_practice(self):
        """浏览器使用练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("浏览器使用练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🌐 浏览器使用练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何使用网页浏览器\n\n"
            "练习步骤：\n"
            "1. 打开浏览器（如Chrome、Edge）\n"
            "2. 在地址栏输入网址（如www.baidu.com）\n"
            "3. 使用搜索引擎搜索信息\n"
            "4. 学习使用标签页：新建、切换、关闭\n"
            "5. 了解浏览器的基本功能：前进、后退、刷新\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def image_viewer_practice(self):
        """图片查看练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("图片查看练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🖼️ 图片查看练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何查看和管理图片\n\n"
            "练习步骤：\n"
            "1. 打开文件资源管理器，找到图片文件夹\n"
            "2. 双击图片文件打开查看\n"
            "3. 使用Windows照片查看器查看图片\n"
            "4. 尝试图片的基本操作：放大、缩小、旋转\n"
            "5. 了解如何批量查看图片\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def document_editing_practice(self):
        """文档编辑练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("文档编辑练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="📝 文档编辑练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何编辑文档\n\n"
            "练习步骤：\n"
            "1. 打开记事本或Word等文字处理软件\n"
            "2. 输入一段文字\n"
            "3. 学习文本选择：单击、双击、三击选择\n"
            "4. 尝试文本格式调整：复制、粘贴、删除\n"
            "5. 保存文档并关闭\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def media_playback_practice(self):
        """媒体播放练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("媒体播放练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🎵 媒体播放练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何播放音乐和视频\n\n"
            "练习步骤：\n"
            "1. 打开音乐播放器（如Windows Media Player）\n"
            "2. 播放一首音乐，学习基本控制：播放、暂停、停止\n"
            "3. 打开视频播放器（如 Movies & TV）\n"
            "4. 播放一段视频，调整音量和播放进度\n"
            "5. 了解如何添加媒体到播放列表\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def system_update_practice(self):
        """系统更新练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("系统更新练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🔄 系统更新练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习如何更新操作系统\n\n"
            "练习步骤：\n"
            "1. 打开Windows设置（Win+I）\n"
            "2. 点击'更新和安全'\n"
            "3. 检查Windows更新\n"
            "4. 了解更新的重要性\n"
            "5. 学习如何查看更新历史\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def security_practice(self):
        """安全防护练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("安全防护练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🛡️ 安全防护练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习电脑安全防护知识\n\n"
            "练习步骤：\n"
            "1. 了解Windows Defender的基本功能\n"
            "2. 学习如何扫描电脑病毒\n"
            "3. 了解防火墙的作用\n"
            "4. 学习创建强密码的方法\n"
            "5. 了解如何识别钓鱼网站\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def show_progress(self):
        """显示学习进度"""
        self.clear_content()
        
        progress_frame = ttk.LabelFrame(self.content_frame, text="学习进度", padding=20)
        progress_frame.pack(fill=tk.BOTH, expand=True)
        
        progress_title = ttk.Label(
            progress_frame,
            text="学习进度跟踪",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        progress_title.pack(pady=20)
        
        # 创建进度项
        progress_items = [
            "基础知识",
            "鼠标操作",
            "键盘操作",
            "快捷键",
            "文件管理",
            "系统设置"
        ]
        
        # 清空之前的进度条变量
        self.progress_vars.clear()
        
        progress_list = ttk.Frame(progress_frame)
        progress_list.pack(fill=tk.X, pady=10)
        
        for item in progress_items:
            item_frame = ttk.Frame(progress_list, style="TFrame")
            item_frame.pack(fill=tk.X, pady=8, padx=10)
            
            item_label = ttk.Label(
                item_frame,
                text=item,
                font=("SimHei", 12),
                width=15,
                foreground="#495057"
            )
            item_label.pack(side=tk.LEFT, padx=10)
            
            # 创建进度条
            progress_var = tk.DoubleVar(value=0)
            self.progress_vars.append(progress_var)
            
            progress_bar = ttk.Progressbar(
                item_frame,
                variable=progress_var,
                length=300,
                mode="determinate",
                style="Horizontal.TProgressbar"
            )
            progress_bar.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
            
            # 创建完成按钮
            complete_button = ttk.Button(
                item_frame,
                text="标记完成",
                command=lambda var=progress_var: self.mark_completed(var),
                width=10,
                style="TButton"
            )
            complete_button.pack(side=tk.RIGHT, padx=10)
        
        # 总进度
        total_progress_frame = ttk.Frame(progress_frame)
        total_progress_frame.pack(fill=tk.X, pady=30, padx=10)
        
        total_label = ttk.Label(
            total_progress_frame,
            text="总进度：",
            font=("SimHei", 14, "bold"),
            width=15,
            foreground="#495057"
        )
        total_label.pack(side=tk.LEFT, padx=10)
        
        total_bar = ttk.Progressbar(
            total_progress_frame,
            variable=self.total_var,
            length=300,
            mode="determinate",
            style="Horizontal.TProgressbar"
        )
        total_bar.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        
        self.total_percent_label = ttk.Label(
            total_progress_frame,
            text="0%",
            font=("SimHei", 14, "bold"),
            width=5,
            foreground="#007bff"
        )
        self.total_percent_label.pack(side=tk.RIGHT, padx=10)
        
        # 鼓励文本
        encouragement_text = ttk.Label(
            progress_frame,
            text="继续努力，您已经迈出了学习电脑的第一步！",
            font=("SimHei", 13),
            foreground="#007bff"
        )
        encouragement_text.pack(pady=20, anchor=tk.CENTER)
    
    def show_about(self):
        """显示关于软件"""
        self.clear_content()
        
        about_frame = ttk.LabelFrame(self.content_frame, text="关于电脑小助手", padding=20)
        about_frame.pack(fill=tk.BOTH, expand=True)
        
        about_title = ttk.Label(
            about_frame,
            text="电脑小助手 v1.0.0",
            font=("SimHei", 16, "bold"),
            foreground="#3366cc"
        )
        about_title.pack(pady=20)
        
        about_text = ttk.Label(
            about_frame,
            text="一款专为电脑新手设计的学习工具\n\n"
            "功能特点：\n"
            "• 电脑基础知识教学\n"
            "• 电脑操作指南和练习\n"
            "• 交互式学习模式\n"
            "• 系统状态检测和基础工具\n"
            "• 学习进度跟踪\n\n"
            "使用Python语言开发，轻量高效\n\n"
            "凌然 制",
            font=("SimHei", 12),
            justify=tk.LEFT
        )
        about_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    
    def clear_content(self):
        """清空内容区域"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def create_scrollable_frame(self, parent):
        """创建带有滚动条的框架"""
        # 创建主框架
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建滚动条
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 创建画布
        canvas = tk.Canvas(
            main_frame,
            yscrollcommand=scrollbar.set,
            bg="#f8f9fa",
            highlightthickness=0
        )
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # 配置滚动条
        scrollbar.config(command=canvas.yview)
        
        # 创建内部框架
        inner_frame = ttk.Frame(canvas, style="TFrame")
        inner_frame.pack(fill=tk.BOTH, expand=True)
        
        # 将内部框架添加到画布
        canvas.create_window((0, 0), window=inner_frame, anchor=tk.NW)
        
        # 绑定事件，当内容变化时更新滚动区域
        def update_scroll_region():
            canvas.update_idletasks()
            canvas.config(scrollregion=canvas.bbox("all"))
        
        inner_frame.bind("<Configure>", lambda e: update_scroll_region())
        
        # 绑定鼠标滚轮事件
        def on_mouse_wheel(event):
            try:
                # 计算滚动距离
                delta = -1 * int(event.delta / 120)
                # 滚动画布
                canvas.yview_scroll(delta, "units")
            except Exception:
                # 组件可能已销毁，忽略错误
                pass
        
        # 绑定鼠标滚轮事件到画布
        canvas.bind("<MouseWheel>", on_mouse_wheel)
        
        # 为了确保在内容区域都能滚动，绑定到内部框架
        inner_frame.bind("<MouseWheel>", on_mouse_wheel)
        
        return inner_frame
    
    def check_system_status(self):
        """检查系统状态"""
        messagebox.showinfo(
            "系统状态",
            f"操作系统：{sys.platform}\n"
            f"Python版本：{sys.version}\n\n"
            "电脑小助手正在努力工作中！\n"
            "您的电脑状态良好，可以正常使用。"
        )
    
    def open_task_manager(self):
        """打开任务管理器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["taskmgr.exe"])
                messagebox.showinfo("任务管理器", "任务管理器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开任务管理器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_file_explorer(self):
        """打开文件资源管理器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["explorer.exe"])
                messagebox.showinfo("文件资源管理器", "文件资源管理器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开文件资源管理器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_notepad(self):
        """打开记事本"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["notepad.exe"])
                messagebox.showinfo("记事本", "记事本已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开记事本: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_paint(self):
        """打开画图工具"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["mspaint.exe"])
                messagebox.showinfo("画图工具", "画图工具已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开画图工具: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def open_browser(self):
        """打开浏览器"""
        if os.name == "nt":  # Windows
            try:
                subprocess.Popen(["cmd", "/c", "start", "https://www.baidu.com"])
                messagebox.showinfo("浏览器", "浏览器已打开！")
            except Exception as e:
                messagebox.showerror("错误", f"无法打开浏览器: {e}")
        else:
            messagebox.showinfo("提示", "此功能仅在Windows系统可用")
    
    def mark_completed(self, var):
        """标记任务为完成"""
        var.set(100)
        # 更新总进度
        self.update_total_progress()
        messagebox.showinfo("成功", "任务已标记为完成！")
    
    def update_total_progress(self):
        """更新总进度"""
        if not self.progress_vars:
            return
        
        total = len(self.progress_vars)
        completed = 0
        
        for var in self.progress_vars:
            if var.get() >= 100:
                completed += 1
        
        percentage = (completed / total) * 100
        self.total_var.set(percentage)
        
        # 更新百分比标签
        if self.total_percent_label:
            self.total_percent_label.config(text=f"{int(percentage)}%")
    
    def mouse_practice(self):
        """鼠标操作练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("鼠标操作练习")
        practice_window.geometry("700x500")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="🖱️ 鼠标操作练习",
            font=("SimHei", 18, "bold"),
            foreground="#007bff"
        )
        practice_title.pack(pady=20)
        
        # 创建练习说明
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：熟悉鼠标的基本操作\n\n"
            "请按照以下步骤进行练习：\n"
            "1. 单击练习：点击下方的彩色按钮\n"
            "2. 双击练习：双击下方的图标\n"
            "3. 右键练习：右键点击下方的区域\n"
            "4. 滚动练习：在下方区域滚动鼠标滚轮\n"
            "5. 拖动练习：拖动下方的方块到目标区域",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=10, anchor=tk.W)
        
        # 创建练习区域容器
        practice_container = ttk.LabelFrame(practice_frame, text="练习区域", padding=20)
        practice_container.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # 1. 单击练习
        click_frame = ttk.LabelFrame(practice_container, text="1. 单击练习", padding=15)
        click_frame.pack(fill=tk.X, pady=10)
        
        click_count = tk.IntVar(value=0)
        
        def on_click():
            click_count.set(click_count.get() + 1)
            click_label.config(text=f"点击次数：{click_count.get()}")
        
        click_button = ttk.Button(click_frame, text="点击我", command=on_click, width=20)
        click_button.pack(side=tk.LEFT, padx=10)
        
        click_label = ttk.Label(click_frame, text="点击次数：0")
        click_label.pack(side=tk.LEFT, padx=10)
        
        # 2. 双击练习
        double_click_frame = ttk.LabelFrame(practice_container, text="2. 双击练习", padding=15)
        double_click_frame.pack(fill=tk.X, pady=10)
        
        double_click_count = tk.IntVar(value=0)
        
        def on_double_click(event):
            double_click_count.set(double_click_count.get() + 1)
            double_click_label.config(text=f"双击次数：{double_click_count.get()}")
        
        double_click_label = ttk.Label(double_click_frame, text="双击次数：0")
        double_click_label.pack(side=tk.LEFT, padx=10)
        
        double_click_area = ttk.Label(double_click_frame, text="双击这里", padding=10, relief=tk.RAISED)
        double_click_area.pack(side=tk.LEFT, padx=10)
        double_click_area.bind("<Double-1>", on_double_click)
        
        # 3. 右键练习
        right_click_frame = ttk.LabelFrame(practice_container, text="3. 右键练习", padding=15)
        right_click_frame.pack(fill=tk.X, pady=10)
        
        right_click_count = tk.IntVar(value=0)
        
        def on_right_click(event):
            right_click_count.set(right_click_count.get() + 1)
            right_click_label.config(text=f"右键次数：{right_click_count.get()}")
            # 显示右键菜单
            menu = tk.Menu(practice_window, tearoff=0)
            menu.add_command(label="选项1")
            menu.add_command(label="选项2")
            menu.add_separator()
            menu.add_command(label="取消")
            menu.post(event.x_root, event.y_root)
        
        right_click_label = ttk.Label(right_click_frame, text="右键次数：0")
        right_click_label.pack(side=tk.LEFT, padx=10)
        
        right_click_area = ttk.Label(right_click_frame, text="右键点击这里", padding=10, relief=tk.RAISED)
        right_click_area.pack(side=tk.LEFT, padx=10)
        right_click_area.bind("<Button-3>", on_right_click)
        
        # 4. 滚动练习
        scroll_frame = ttk.LabelFrame(practice_container, text="4. 滚动练习", padding=15)
        scroll_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        scroll_text = """
这里是一段长文本，用于测试鼠标滚轮操作。
请使用鼠标滚轮上下滚动查看内容。

滚动向上：文本向上移动
滚动向下：文本向下移动

这是第三行文本
这是第四行文本
这是第五行文本
这是第六行文本
这是第七行文本
这是第八行文本
这是第九行文本
这是第十行文本
这是第十一行文本
这是第十二行文本
这是第十三行文本
这是第十四行文本
这是第十五行文本
        """
        
        scroll_text_widget = tk.Text(scroll_frame, height=8, wrap=tk.WORD)
        scroll_text_widget.insert(tk.END, scroll_text)
        scroll_text_widget.pack(fill=tk.BOTH, expand=True)
        
        # 5. 拖动练习
        drag_frame = ttk.LabelFrame(practice_container, text="5. 拖动练习", padding=15)
        drag_frame.pack(fill=tk.X, pady=10)
        
        drag_canvas = tk.Canvas(drag_frame, width=600, height=100, bg="#f8f9fa", relief=tk.SUNKEN)
        drag_canvas.pack()
        
        # 创建可拖动的方块
        drag_item = drag_canvas.create_rectangle(50, 30, 100, 80, fill="#007bff", tags="draggable")
        
        # 创建目标区域
        drag_canvas.create_rectangle(450, 30, 550, 80, fill="#e9ecef", outline="#007bff", width=2)
        drag_canvas.create_text(500, 55, text="目标区域", fill="#495057")
        
        # 拖动功能
        drag_data = {"x": 0, "y": 0}
        
        def start_drag(event):
            item = drag_canvas.find_closest(event.x, event.y)[0]
            if "draggable" in drag_canvas.gettags(item):
                drag_data["x"] = event.x
                drag_data["y"] = event.y
        
        def do_drag(event):
            item = drag_canvas.find_closest(event.x, event.y)[0]
            if "draggable" in drag_canvas.gettags(item):
                dx = event.x - drag_data["x"]
                dy = event.y - drag_data["y"]
                drag_canvas.move(item, dx, dy)
                drag_data["x"] = event.x
                drag_data["y"] = event.y
        
        drag_canvas.bind("<Button-1>", start_drag)
        drag_canvas.bind("<B1-Motion>", do_drag)
        
        # 完成按钮
        finish_button = ttk.Button(practice_frame, text="完成练习", command=practice_window.destroy)
        finish_button.pack(side=tk.RIGHT, pady=10, padx=20)
    
    def keyboard_practice(self):
        """键盘操作练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("键盘操作练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="⌨️ 键盘操作练习",
            font=("SimHei", 18, "bold"),
            foreground="#3366cc"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：熟悉键盘的基本操作\n\n"
            "练习步骤：\n"
            "1. 输入以下文字：Hello, World! 你好，世界！\n"
            "2. 使用Backspace删除错误字符\n"
            "3. 使用Enter键换行\n"
            "4. 使用方向键移动光标\n"
            "5. 尝试使用以下快捷键：\n"
            "   • Ctrl+C (复制) - 先选中一些文字\n"
            "   • Ctrl+V (粘贴) - 在其他地方粘贴\n\n",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=10, anchor=tk.W)
        
        # 创建输入区域
        input_label = ttk.Label(
            practice_frame,
            text="输入练习：",
            font=("SimHei", 11)
        )
        input_label.pack(padx=20, pady=10, anchor=tk.W)
        
        input_text = tk.Text(
            practice_frame,
            width=60,
            height=8,
            font=("SimHei", 11)
        )
        input_text.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # 创建完成按钮
        finish_button = ttk.Button(
            practice_frame,
            text="完成练习",
            command=practice_window.destroy
        )
        finish_button.pack(pady=20)
    
    def file_management_practice(self):
        """文件管理练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("文件管理练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="📂 文件管理练习",
            font=("SimHei", 18, "bold"),
            foreground="#3366cc"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：学习基本的文件管理操作\n\n"
            "练习步骤：\n"
            "1. 打开文件资源管理器\n"
            "2. 创建一个新文件夹，命名为'练习文件夹'\n"
            "3. 在文件夹中创建一个文本文档，命名为'练习文件.txt'\n"
            "4. 在文档中输入一些内容并保存\n"
            "5. 复制该文件到桌面\n"
            "6. 删除原文件，然后从回收站恢复\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # 创建打开资源管理器按钮
        explorer_button = ttk.Button(
            practice_frame,
            text="打开文件资源管理器",
            command=self.open_file_explorer
        )
        explorer_button.pack(pady=20)
    
    def system_settings_practice(self):
        """系统设置练习"""
        practice_window = tk.Toplevel(self.root)
        practice_window.title("系统设置练习")
        practice_window.geometry("600x400")
        
        practice_frame = ttk.Frame(practice_window, padding=20)
        practice_frame.pack(fill=tk.BOTH, expand=True)
        
        practice_title = ttk.Label(
            practice_frame,
            text="⚙️ 系统设置练习",
            font=("SimHei", 18, "bold"),
            foreground="#3366cc"
        )
        practice_title.pack(pady=20)
        
        practice_text = ttk.Label(
            practice_frame,
            text="练习目标：了解基本的系统设置\n\n"
            "练习步骤：\n"
            "1. 打开系统设置（Win+I）\n"
            "2. 查看显示设置，调整屏幕亮度\n"
            "3. 查看个性化设置，更改桌面背景\n"
            "4. 查看时间和语言设置，确认时区正确\n"
            "5. 查看系统信息，了解电脑配置\n\n"
            "完成练习后，请关闭此窗口。",
            font=("SimHei", 11),
            justify=tk.LEFT
        )
        practice_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = ComputerBuddyGUI(root)
    root.mainloop()
