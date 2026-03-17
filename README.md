# 🎥 坐姿监控系统 (Posture Monitor)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey)

一个基于 OpenCV 的智能坐姿监控工具,通过摄像头实时检测人脸距离,帮助你保持健康的用眼距离,预防近视和颈椎病。

[功能特性](#-功能特性) • [快速开始](#-快速开始) • [使用说明](#-使用说明) • [配置参数](#️-配置参数) • [常见问题](#-常见问题)

</div>

---

## ✨ 功能特性

### 🎯 核心功能

- **实时距离监控**: 基于人脸宽度检测,精准判断你与屏幕的距离
- **智能提醒系统**: 
  - ⏱️ 异常持续 3 秒 → 🔊 语音提醒
  - ⏱️ 异常持续 30 秒 → 📱 企业微信通知
- **可视化界面**: 实时显示距离状态,颜色标识(绿/黄/红/橙)
- **中文友好**: 完整中文界面,清晰易懂
- **企业微信集成**: 支持群机器人推送详细状态报告

### 🛡️ 智能特性

- **防误报机制**: 持续异常才提醒,避免瞬时波动
- **冷却期保护**: 避免频繁打扰(语音10秒/企微5分钟)
- **个性化校准**: 根据个人习惯调整最佳距离范围
- **日志记录**: 自动记录不良姿势,便于分析改进
- **截图功能**: 按 's' 键保存当前画面

---

## 📸 效果展示

### 实时监控界面

<p align="center">
  <img src="Screenshot_style_image_of_a_po_2026-03-16T07-24-14.png" width="700">
</p>

程序运行时会实时显示你与屏幕的距离:
- ✅ **绿色显示**: 距离正常 (40-60cm)
- ⚠️ **黄色显示**: 距离偏近 (30-40cm) 
- ❌ **红色显示**: 距离过近 (< 30cm),触发提醒

### 正确坐姿示范

<p align="center">
  <img src="Real_world_usage_scenario_illu_2026-03-16T07-24-20.png" width="700">
</p>

**保持 40-60cm 距离的好处**:
- 👁️ 预防近视,减少眼部疲劳
- 🦴 保护颈椎,避免长期低头
- 💡 提高效率,舒适的姿势更专注

### 智能提醒通知

<p align="center">
  <img src="WeChat_Work__企业微信__mobile_noti_2026-03-16T07-24-01.png" width="350">
</p>

**多重提醒机制**:
1. **语音提醒** (3秒后): 电脑发出语音提示 "请注意坐姿"
2. **企业微信通知** (30秒后): 手机推送详细消息
3. **持续监控**: 直到你调整到正确距离

### 距离状态说明

| 人脸宽度 | 状态 | 显示颜色 | 提醒方式 |
|---------|------|---------|---------|
| 220-240px | 🟢 距离正常 | 绿色 | 无提醒 |
| 200-220px / 240-260px | 🟡 距离警告 | 黄色 | 仅界面提示 |
| >260px | 🔴 距离异常-太近 | 红色 | 语音+企微 |
| <200px | 🟠 距离异常-太远 | 橙色 | 语音+企微 |

---

## 🚀 快速开始

<p align="center">
  <img src="Simple_3_panel_installation_gu_2026-03-16T07-25-24.png" width="700">
  <br>
  <em>只需3步即可开始使用,整个过程不超过2分钟!</em>
</p>

### 前置要求

- **操作系统**: macOS 10.14+ (理论支持 Windows/Linux,需调整语音命令)
- **Python**: 3.8 或更高版本
- **摄像头**: 内置或外接摄像头
- **存储空间**: 约 200MB (含依赖)

### 安装步骤

#### 1. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/posture-monitor.git
cd posture-monitor
```

#### 2. 安装依赖

```bash
pip3 install -r requirements.txt
```

依赖列表:
- `opencv-python>=4.8.0` - 计算机视觉库
- `numpy>=1.24.0` - 数组计算
- `Pillow>=10.0.0` - 图像处理(中文渲染)
- `requests>=2.28.0` - HTTP 请求(企微通知)

#### 3. 运行程序

```bash
python3 posture_monitor.py
```

#### 4. 首次校准

1. 启动后保持你觉得舒适的坐姿
2. 查看窗口显示的 "Face Width" 数值
3. 修改配置文件,设置最佳距离范围(详见[配置参数](#️-配置参数))

---

## 📖 使用说明

### 快捷键

| 按键 | 功能 |
|------|------|
| `q` | 退出程序 |
| `s` | 截图保存(保存到 `screenshots/` 目录) |

### 启动方式

#### 方式1: 命令行启动

```bash
cd posture-monitor
python3 posture_monitor.py
```

#### 方式2: 双击启动(macOS)

```bash
# 给启动脚本添加权限
chmod +x 启动坐姿监控.command

# 然后双击文件即可
```

#### 方式3: 后台运行

```bash
nohup python3 posture_monitor.py > posture_monitor.log 2>&1 &
```

停止后台运行:
```bash
pkill -f posture_monitor.py
```

---

## ⚙️ 配置参数

打开 `posture_monitor.py`,在文件开头可以自定义以下参数:

### 距离阈值配置(第11-18行)

```python
# 距离阈值配置
FACE_WIDTH_MIN = 200                # 太远警告线
FACE_WIDTH_MAX = 260                # 太近警告线
OPTIMAL_FACE_WIDTH_MIN = 220        # 最佳距离下限
OPTIMAL_FACE_WIDTH_MAX = 240        # 最佳距离上限
```

**如何校准最佳距离**:
1. 启动程序,保持舒适坐姿
2. 观察 "Face Width" 数值(假设为 235px)
3. 设置 `OPTIMAL_FACE_WIDTH_MIN = 225` (数值-10)
4. 设置 `OPTIMAL_FACE_WIDTH_MAX = 245` (数值+10)

---

### 提醒配置(第20-23行)

```python
# 提醒配置
WARNING_DURATION = 3                # 语音提醒触发时长(秒)
WARNING_COOLDOWN = 10               # 语音提醒冷却时间(秒)
WECOM_NOTIFY_DURATION = 30          # 企微通知触发时长(秒)
```

---

### 功能开关(第25-30行)

```python
# 功能开关
ENABLE_AUDIO = True                 # 语音提醒
ENABLE_WECOM = True                 # 企业微信通知
ENABLE_LOG = True                   # 日志记录

# 企业微信配置
WECOM_WEBHOOK = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY_HERE"
```

---

## 📱 企业微信通知配置

### 第1步: 获取 Webhook 地址

1. 在企业微信中创建或选择一个群
2. 群设置 → **群机器人** → **添加机器人**
3. 给机器人起名(如 "坐姿监控助手")
4. 复制 **Webhook 地址**

地址格式:
```
https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
```

### 第2步: 修改配置

打开 `posture_monitor.py`,找到第 29-30 行:

```python
WECOM_WEBHOOK = "粘贴你的Webhook地址"
ENABLE_WECOM = True  # 设为 False 可禁用企微通知
```

### 第3步: 测试通知

1. 启动程序
2. 故意离开正常坐姿(靠很近或退很远)
3. 保持 30 秒以上
4. 查看企业微信群是否收到通知

### 通知消息示例

```markdown
🚨 坐姿提醒
> 状态: ❌ 距离异常 - 太近
> 持续时长: 32秒
> 触发时间: 15:23:45
> 人脸宽度: 285px
> 正常范围: 220-240px

💡 请调整坐姿，保持健康距离！
```

---

## 📁 文件结构

```
posture-monitor/
├── posture_monitor.py              # 主程序(约450行)
├── requirements.txt                # 依赖列表
├── 启动坐姿监控.command             # macOS 启动脚本
├── README.md                       # 项目说明文档
├── LICENSE                         # MIT 许可协议
├── .gitignore                      # Git 忽略规则
│
├── haarcascade_frontalface_default.xml  # 人脸检测模型(自动下载)
├── posture_log_YYYYMMDD.txt        # 自动生成: 姿势日志
├── posture_monitor.log             # 自动生成: 运行日志
└── screenshots/                    # 自动生成: 截图保存目录
```

---

## 🔧 常见问题

### Q1: 提示"摄像头访问被拒绝"

**解决方法**:
1. 打开 **系统偏好设置** → **安全性与隐私** → **隐私**
2. 左侧选择 **"相机"**
3. 勾选 **"终端.app"** 或 **"Python"**
4. 重启程序

---

### Q2: 人脸检测不准确

**可能原因**:
- 光线不足或逆光
- 摄像头角度不佳
- 有遮挡物(口罩/帽子)

**解决方法**:
- 确保光线充足
- 调整摄像头角度,正对面部
- 移除遮挡物

---

### Q3: 提示找不到 opencv 或其他库

**解决方法**:
```bash
pip3 install --upgrade opencv-python numpy Pillow requests
```

如果使用虚拟环境:
```bash
python3 -m venv venv
source venv/bin/activate
pip3 install -r requirements.txt
```

---

### Q4: 企业微信通知没收到

**检查清单**:
- [ ] `ENABLE_WECOM = True` (第30行)
- [ ] Webhook 地址正确(第29行)
- [ ] 异常状态持续超过30秒
- [ ] 距离上次通知超过5分钟(防骚扰冷却期)
- [ ] 网络连接正常

---

### Q5: macOS 提示"无法打开,因为无法验证开发者"

**解决方法**:
- 按住 `Control` 键点击文件
- 选择 **"打开"**
- 点击确认对话框中的 **"打开"**

---

### Q6: 想在 Windows/Linux 上使用

**修改语音提醒命令**(第 183-194 行):

**Windows**:
```python
# 将 os.system(f'say "{message}"')
# 改为:
import pyttsx3
engine = pyttsx3.init()
engine.say(message)
engine.runAndWait()
```

**Linux**:
```python
# 将 os.system(f'say "{message}"')
# 改为:
os.system(f'espeak "{message}"')
# 需安装: sudo apt-get install espeak
```

---

## 💡 使用建议

### 首次使用

1. **校准最佳距离**: 记录舒适坐姿时的人脸宽度,修改配置
2. **测试提醒**: 故意靠近/远离屏幕,验证语音和企微通知
3. **调整参数**: 根据个人习惯调整提醒时长

### 日常使用

- 启动后可最小化窗口(或移到角落),不影响工作
- 听到语音提醒立即调整坐姿
- 收到企微通知说明问题严重,需要重视

### 健康提醒

- 👀 **用眼距离**: 50-70cm 为宜
- ⏰ **休息频率**: 每 45 分钟休息 5 分钟
- 💪 **颈椎保护**: 保持屏幕与视线平行
- 🧘 **坐姿标准**: 保持"三个90度"(膝盖/腰部/手肘)

---

## 🛠️ 技术栈

- **Python 3.8+**: 主要编程语言
- **OpenCV**: 计算机视觉处理
  - Haar Cascade: 人脸检测算法
- **NumPy**: 数组计算和数据处理
- **Pillow**: 图像处理和中文渲染
- **Requests**: HTTP 请求(企微通知)

---

## 🎯 适用场景

- ✅ 长时间电脑办公人员
- ✅ 在线学习/编程学生
- ✅ 预防近视/颈椎病患者
- ✅ 儿童使用电脑监管
- ✅ 远程办公健康管理

---

## 🚧 后续优化方向

### v2.0 规划功能

<p align="center">
  <img src="Daily_health_report_dashboard_2026-03-16T07-23-56.png" width="700">
  <br>
  <em>未来将加入每日健康报告功能</em>
</p>

**正在开发/计划中的功能**:

- [ ] **每日健康报告** - 统计分析全天坐姿数据
  - 监控时长统计
  - 提醒次数分析
  - 平均距离计算
  - 最佳/最差时段识别
  - 趋势图表可视化
  
- [ ] **多人检测** - 支持办公室场景
- [ ] **驼背检测** - 基于 MediaPipe 姿态估计
- [ ] **手机端推送** - iOS/Android 通知
- [ ] **番茄钟集成** - 工作休息提醒
- [ ] **跨平台 GUI** - Electron/Qt 桌面应用
- [ ] **机器学习优化** - 提升检测准确度
- [ ] **更多通知方式** - 钉钉/飞书/邮件

**欢迎贡献代码或提出建议!** 在 Issues 中讨论你想要的功能。

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request!

### 提交 Issue

- 使用清晰的标题描述问题
- 提供详细的复现步骤
- 附上错误日志或截图
- 说明你的系统环境(OS/Python版本)

### 提交 Pull Request

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的改动 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

---

## 📄 许可协议

本项目采用 [MIT License](LICENSE) 开源协议。

这意味着你可以:
- ✅ 自由使用(个人/商业)
- ✅ 修改源代码
- ✅ 分发副本
- ✅ 私有使用

唯一要求:
- 📋 保留原作者版权声明

---

## 👨‍💻 作者

**您的名字**

- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- 邮箱: your.email@example.com

---

## 🙏 致谢

- [OpenCV](https://opencv.org/) - 强大的计算机视觉库
- [Haar Cascade](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html) - 高效的人脸检测算法
- 企业微信 - 提供便捷的机器人通知接口

---

## 📊 项目状态

![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/posture-monitor?style=social)
![GitHub forks](https://img.shields.io/github/forks/YOUR_USERNAME/posture-monitor?style=social)
![GitHub issues](https://img.shields.io/github/issues/YOUR_USERNAME/posture-monitor)
![GitHub last commit](https://img.shields.io/github/last-commit/YOUR_USERNAME/posture-monitor)

---

<div align="center">

**如果这个项目对你有帮助,请给个 ⭐ Star 支持一下!**

Made with ❤️ by [YOUR_NAME]

</div>
