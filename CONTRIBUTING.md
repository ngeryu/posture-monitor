# 贡献指南 (Contributing Guide)

感谢你对坐姿监控系统项目的兴趣! 🎉

## 🤝 如何贡献

### 报告 Bug

如果你发现了 Bug,请[创建一个 Issue](../../issues/new),并包含以下信息:

- **清晰的标题**: 简短描述问题
- **复现步骤**: 详细说明如何重现问题
- **期望行为**: 说明你期望发生什么
- **实际行为**: 说明实际发生了什么
- **环境信息**:
  - 操作系统及版本(如 macOS 13.0)
  - Python 版本(如 Python 3.9.6)
  - 依赖库版本(opencv-python, numpy 等)
- **错误日志**: 附上完整的错误信息或日志
- **截图**: 如果有界面问题,附上截图

### 提出新功能

如果你有好的想法,欢迎[创建一个 Feature Request](../../issues/new):

- **功能描述**: 详细说明你的想法
- **使用场景**: 这个功能解决什么问题
- **实现建议**: 如果有技术方案,可以分享
- **优先级**: 说明这个功能的重要性

### 提交代码

#### 第1步: Fork 仓库

点击页面右上角的 "Fork" 按钮

#### 第2步: 克隆到本地

```bash
git clone https://github.com/YOUR_USERNAME/posture-monitor.git
cd posture-monitor
```

#### 第3步: 创建分支

```bash
git checkout -b feature/your-feature-name
# 或
git checkout -b fix/your-bug-fix
```

分支命名规范:
- `feature/xxx` - 新功能
- `fix/xxx` - Bug 修复
- `docs/xxx` - 文档更新
- `refactor/xxx` - 代码重构
- `test/xxx` - 测试相关

#### 第4步: 开发和测试

- 遵循现有的代码风格
- 添加必要的注释
- 确保代码能正常运行
- 如果可能,添加测试用例

#### 第5步: 提交更改

```bash
git add .
git commit -m "feat: 添加新功能描述"
```

Commit 信息格式:
- `feat: 新功能`
- `fix: Bug修复`
- `docs: 文档更新`
- `style: 代码格式调整`
- `refactor: 代码重构`
- `test: 测试相关`
- `chore: 构建/工具相关`

#### 第6步: 推送到 GitHub

```bash
git push origin feature/your-feature-name
```

#### 第7步: 创建 Pull Request

1. 打开你 Fork 的仓库页面
2. 点击 "Compare & pull request"
3. 填写 PR 标题和描述:
   - 说明做了什么改动
   - 解决了什么问题
   - 如何测试
4. 点击 "Create pull request"

## 📝 代码规范

### Python 代码风格

- 遵循 [PEP 8](https://pep8.org/) 规范
- 使用 4 个空格缩进
- 函数名使用小写+下划线(如 `detect_face_distance`)
- 类名使用驼峰命名(如 `PostureMonitor`)
- 常量使用大写+下划线(如 `FACE_WIDTH_MAX`)

### 注释规范

```python
def detect_face_distance(frame, face_cascade):
    """
    检测人脸距离
    
    Args:
        frame: 视频帧
        face_cascade: 人脸检测器
    
    Returns:
        tuple: (人脸宽度, 人脸矩形, 状态)
               状态可能为: 'normal', 'too_close', 'too_far'
    """
    # 实现代码...
```

### 提交前检查清单

- [ ] 代码能正常运行
- [ ] 没有语法错误
- [ ] 添加了必要的注释
- [ ] 更新了相关文档
- [ ] 测试了主要功能
- [ ] 没有破坏现有功能

## 🎯 开发建议

### 本地开发环境

推荐使用虚拟环境:

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

### 调试技巧

启用详细日志:

```python
# 在 posture_monitor.py 开头添加
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 常见开发任务

**添加新的距离状态**:
1. 修改 `detect_face_distance()` 函数
2. 更新 `draw_ui()` 中的颜色映射
3. 更新 README 中的状态表格

**添加新的提醒方式**:
1. 创建新的通知函数(参考 `send_wecom_notification()`)
2. 在主循环中调用
3. 添加配置开关

**优化检测算法**:
1. 修改 `detect_face_distance()` 函数
2. 调整参数和阈值
3. 测试不同光照和距离下的效果

## 🐛 已知问题

当前需要改进的地方:

- [ ] 光线不足时检测不稳定
- [ ] 多人场景支持
- [ ] Windows/Linux 语音提醒适配
- [ ] 更精确的距离计算(使用双目摄像头)
- [ ] GUI 配置界面

欢迎认领这些问题!

## 📞 联系方式

有任何问题可以:

- 创建 [Issue](../../issues)
- 在 [Discussions](../../discussions) 讨论
- 提交 Pull Request

## 📄 许可协议

贡献的代码将采用 [MIT License](LICENSE) 开源协议。

---

再次感谢你的贡献! ❤️
