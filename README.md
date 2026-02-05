# Computer Buddy (电脑小助手)
作者：凌然 | Linrane

专为电脑新手设计的轻量级学习工具，帮助快速掌握电脑基础操作与核心知识。这也是我尝试来开发的第一个小工具，借助了ai的手段，目的就是为了创造出一个能让小白掌握一些基本知识和电脑技巧小玩意。
至于界面为什么这么复古看起来还罗里吧嗦的嘛……自然是学艺不太精良，就只能做到这种程度了，相信以后可能会带来更多更好的内容吧，人都是在不断进步的嘛！

## 核心功能：
电脑基础：硬件/软件/文件系统/安全/网络/故障排查
操作指南：键鼠/快捷键/窗口/文件操作
系统工具：快速访问任务管理器/资源管理器等原生工具
交互式练习：键鼠/文件管理/系统设置实操训练
进度跟踪：标记完成任务，可视化学习进度
基础交互：支持鼠标滚轮滚动浏览内容

## 快速使用
### 方式1：直接运行
下载 `dist/computer-buddy-gui.exe`，双击即可启动，无额外依赖。

### 方式2：源码运行
```bash
# 确保环境为 Python 3.7+
git clone <仓库地址>
cd <仓库目录>
python computer-buddy-gui.py
```

## 技术栈
- 开发语言：Python 3.7+
- GUI 框架：tkinter
- 打包工具：PyInstaller

## 项目结构
```
ComputerBuddy
├── computer-buddy-gui.py  # 主程序
└── dist/                  # 打包产物
    └── computer-buddy-gui.exe
├──README.md              # 项目说明
```

## 开发&打包
```bash
# 安装打包依赖
pip install pyinstaller
# 打包为单文件可执行程序
pyinstaller --onefile --windowed computer-buddy-gui.py
# 产物默认输出至 dist 目录
```

## 联系
有问题或建议，欢迎提Issue交流。
或者帮助我进行二次开发！
不断学习！不断进步！

---

Computer Buddy - 让电脑入门更简单！
