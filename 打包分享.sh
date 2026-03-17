#!/bin/bash
# 坐姿监控系统 - 打包分享脚本
# 自动打包所有必需文件,方便分享给其他人

echo "================================"
echo "📦 开始打包坐姿监控系统..."
echo "================================"
echo ""

# 获取当前目录
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# 检查必需文件
echo "🔍 检查必需文件..."
REQUIRED_FILES=(
    "posture_monitor.py"
    "requirements.txt"
    "启动坐姿监控.command"
)

MISSING_FILES=()
for file in "${REQUIRED_FILES[@]}"; do
    if [ ! -f "$file" ]; then
        MISSING_FILES+=("$file")
    fi
done

if [ ${#MISSING_FILES[@]} -ne 0 ]; then
    echo "❌ 错误: 缺少必需文件:"
    for file in "${MISSING_FILES[@]}"; do
        echo "  - $file"
    done
    echo ""
    echo "请确保在正确的目录下运行此脚本"
    exit 1
fi

echo "✅ 所有必需文件存在"
echo ""

# 设置变量
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
PACKAGE_NAME="坐姿监控系统_v1.0_${TIMESTAMP}"
TEMP_DIR="/tmp/${PACKAGE_NAME}"
OUTPUT_ZIP="${HOME}/Desktop/${PACKAGE_NAME}.zip"

# 创建临时目录
echo "📁 创建打包目录..."
mkdir -p "${TEMP_DIR}"

# 复制核心程序文件
echo "📋 复制核心文件..."
cp posture_monitor.py "${TEMP_DIR}/"
cp requirements.txt "${TEMP_DIR}/"

# 复制或创建README
echo "📖 准备说明文档..."
if [ -f "README_分享版.md" ]; then
    cp README_分享版.md "${TEMP_DIR}/README.md"
elif [ -f "README.md" ]; then
    cp README.md "${TEMP_DIR}/"
else
    # 如果没有README,创建一个简单的
    cat > "${TEMP_DIR}/README.md" << 'README_EOF'
# 坐姿监控系统 v1.0

## 快速开始

### 1. 安装依赖

```bash
pip3 install -r requirements.txt
```

### 2. 启动程序

**macOS**:
```bash
chmod +x 启动坐姿监控.command
./启动坐姿监控.command
```

或双击 `启动坐姿监控.command` 文件

**Windows/Linux**:
```bash
python3 posture_monitor.py
```

### 3. 使用说明

- 保持 **40-60cm** 距离使用电脑
- 距离过近时会自动提醒
- 按 `q` 退出程序

## 配置企业微信通知(可选)

1. 打开企业微信群,添加群机器人
2. 复制 Webhook 地址
3. 编辑 `posture_monitor.py`,修改第29-30行:
   ```python
   WECOM_WEBHOOK = "你的webhook地址"
   ENABLE_WECOM = True
   ```

## 系统要求

- Python 3.8+
- 摄像头
- macOS 10.14+ (推荐)

## 开源许可

MIT License
README_EOF
fi

# 创建通用启动脚本(不包含个人配置)
echo "🔧 生成启动脚本..."
cat > "${TEMP_DIR}/启动坐姿监控.command" << 'SCRIPT_EOF'
#!/bin/bash
# 坐姿监控系统启动脚本
# 双击即可运行

cd "$(dirname "$0")"

echo "================================"
echo "🎥 启动坐姿监控系统..."
echo "================================"
echo ""

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python 3"
    echo ""
    echo "请先安装 Python 3.8 或更高版本"
    echo "下载地址: https://www.python.org/downloads/"
    echo ""
    echo "按任意键退出..."
    read -n 1
    exit 1
fi

echo "✅ Python 版本: $(python3 --version)"
echo ""

# 检查依赖
echo "🔍 检查依赖..."
MISSING_DEPS=()

if ! python3 -c "import cv2" 2>/dev/null; then
    MISSING_DEPS+=("opencv-python")
fi

if ! python3 -c "import numpy" 2>/dev/null; then
    MISSING_DEPS+=("numpy")
fi

if [ ${#MISSING_DEPS[@]} -ne 0 ]; then
    echo "⚠️  缺少依赖,正在安装..."
    echo ""
    
    if command -v pip3 &> /dev/null; then
        pip3 install -r requirements.txt
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "✅ 依赖安装完成!"
            echo ""
        else
            echo ""
            echo "❌ 依赖安装失败"
            echo "请手动运行: pip3 install -r requirements.txt"
            echo ""
            echo "按任意键退出..."
            read -n 1
            exit 1
        fi
    else
        echo "❌ 错误: 未找到 pip3"
        echo "请手动安装依赖: pip3 install -r requirements.txt"
        echo ""
        echo "按任意键退出..."
        read -n 1
        exit 1
    fi
else
    echo "✅ 所有依赖已安装"
    echo ""
fi

# 检查是否已有进程运行
if pgrep -f "posture_monitor.py" > /dev/null; then
    echo "⚠️  检测到已有监控程序在运行"
    echo ""
    echo "选择操作:"
    echo "  1) 重新启动"
    echo "  2) 取消"
    echo ""
    read -p "请输入 (1/2): " answer
    
    if [ "$answer" = "1" ]; then
        echo ""
        echo "🔄 关闭旧程序..."
        pkill -f posture_monitor.py
        sleep 1
    else
        echo ""
        echo "❌ 取消启动"
        sleep 2
        exit 0
    fi
fi

# 启动程序
echo "🚀 正在启动监控程序..."
echo ""
echo "💡 提示:"
echo "  - 保持 40-60cm 距离"
echo "  - 按 'q' 退出程序"
echo "  - 按 's' 截图"
echo ""
echo "================================"
echo ""

python3 posture_monitor.py

EXIT_CODE=$?

echo ""
if [ $EXIT_CODE -eq 0 ]; then
    echo "✅ 程序正常退出"
else
    echo "❌ 程序异常退出 (代码: $EXIT_CODE)"
fi

echo ""
echo "按任意键关闭窗口..."
read -n 1
SCRIPT_EOF

chmod +x "${TEMP_DIR}/启动坐姿监控.command"

# 创建配置说明文件
echo "📝 生成配置指南..."
cat > "${TEMP_DIR}/配置企业微信通知.txt" << 'CONFIG_EOF'
如何启用企业微信通知功能
====================================

第1步: 获取 Webhook 地址
-----------------------
1. 打开企业微信,创建或选择一个群
2. 点击群右上角 ... → 群设置
3. 群机器人 → 添加机器人
4. 给机器人起名(如"坐姿监控助手")
5. 复制 Webhook 地址

地址格式示例:
https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx


第2步: 修改配置文件
-----------------------
1. 用文本编辑器打开 posture_monitor.py
   (推荐: VS Code, Sublime Text, 或系统自带的文本编辑)

2. 找到第 29-30 行:

   WECOM_WEBHOOK = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY_HERE"
   ENABLE_WECOM = True

3. 将 YOUR_KEY_HERE 替换成你的实际 key
   (只替换key部分,保留前面的URL不变)

4. 确认 ENABLE_WECOM = True (启用通知)

5. 保存文件 (Cmd+S 或 Ctrl+S)


第3步: 测试通知
-----------------------
1. 启动程序: 双击"启动坐姿监控.command"

2. 故意触发提醒:
   - 方式A: 坐得离屏幕很近 (< 30cm)
   - 方式B: 离开座位,让摄像头检测不到人脸

3. 保持状态 30 秒以上

4. 查看企业微信群是否收到通知
   通知内容包括:
   - 提醒原因 (距离过近/检测不到人脸)
   - 当前状态
   - 持续时长
   - 触发时间


调整参数 (可选)
-----------------------

修改 posture_monitor.py 中的以下变量:

1. 语音提醒延迟 (默认3秒):
   第21行: VOICE_ALERT_DURATION = 3

2. 企微通知延迟 (默认30秒):
   第23行: WECOM_NOTIFY_DURATION = 30

3. 通知冷却时间 (默认5分钟):
   第240行: last_wecom_time + 300

4. 距离阈值:
   第27行: MIN_FACE_WIDTH = 180  # 过近
   第28行: MAX_FACE_WIDTH = 280  # 过远


常见问题
-----------------------
Q: 不想用企业微信通知怎么办?
A: 将第30行改为: ENABLE_WECOM = False
   或者不修改配置,保持默认即可(默认禁用)

Q: 通知太频繁了?
A: 1) 增大 WECOM_NOTIFY_DURATION (建议60秒以上)
   2) 增大通知冷却时间 (默认300秒=5分钟)

Q: 收不到通知?
A: 1) 检查 Webhook 地址是否正确
   2) 检查 ENABLE_WECOM 是否为 True
   3) 确认企业微信群机器人未被删除
   4) 查看程序运行日志(posture_monitor.log)

Q: 只想要语音提醒,不要企微通知?
A: 保持 ENABLE_WECOM = False 即可
   语音提醒会在3秒后触发,无需配置

Q: 想调整安全距离范围?
A: 修改 MIN_FACE_WIDTH 和 MAX_FACE_WIDTH
   数值越大表示越近,建议范围 180-280
   需要根据你的摄像头和坐姿习惯调整


技术说明
-----------------------
- Face Width 表示检测到的人脸宽度(像素)
- 距离越近,Face Width 数值越大
- 建议保持在 220-250 之间
- 可以通过界面实时查看当前数值,调整到舒适距离后记录

需要帮助?
-----------------------
GitHub: https://github.com/YOUR_USERNAME/posture-monitor
提交 Issue 或查看文档获取更多帮助
CONFIG_EOF

# 复制图片素材(如果存在)
echo "🎨 复制宣传素材..."
ASSET_COUNT=0

if [ -f "Professional_software_product"*.png ]; then
    cp Professional_software_product*.png "${TEMP_DIR}/" 2>/dev/null && ((ASSET_COUNT++))
fi

if [ -f "Screenshot_style_image"*.png ]; then
    cp Screenshot_style_image*.png "${TEMP_DIR}/" 2>/dev/null && ((ASSET_COUNT++))
fi

if [ $ASSET_COUNT -gt 0 ]; then
    echo "✅ 已复制 $ASSET_COUNT 张宣传图片"
else
    echo "ℹ️  未找到宣传图片(可选)"
fi

# 复制使用指南文档(如果存在)
if [ -f "坐姿监控系统使用指南.docx" ]; then
    echo "📄 复制使用指南文档..."
    cp "坐姿监控系统使用指南.docx" "${TEMP_DIR}/"
    echo "✅ 已包含完整使用指南"
fi

echo ""

# 打包成 zip
echo "🗜️  正在压缩打包..."
cd /tmp

if zip -r "${OUTPUT_ZIP}" "${PACKAGE_NAME}" > /dev/null 2>&1; then
    echo "✅ 压缩完成"
else
    echo "❌ 压缩失败"
    rm -rf "${TEMP_DIR}"
    exit 1
fi

# 清理临时文件
echo "🧹 清理临时文件..."
rm -rf "${TEMP_DIR}"

# 计算文件大小
FILE_SIZE=$(du -h "${OUTPUT_ZIP}" | cut -f1)

# 完成
echo ""
echo "================================"
echo "✅ 打包完成!"
echo "================================"
echo ""
echo "📦 文件信息:"
echo "  • 位置: ${OUTPUT_ZIP}"
echo "  • 大小: ${FILE_SIZE}"
echo ""
echo "📂 包含内容:"
echo "  ✓ posture_monitor.py (主程序)"
echo "  ✓ requirements.txt (依赖列表)"
echo "  ✓ 启动坐姿监控.command (启动脚本)"
echo "  ✓ README.md (使用说明)"
echo "  ✓ 配置企业微信通知.txt (配置指南)"
if [ $ASSET_COUNT -gt 0 ]; then
    echo "  ✓ 宣传图片 ($ASSET_COUNT 张)"
fi
if [ -f "${TEMP_DIR}/坐姿监控系统使用指南.docx" ]; then
    echo "  ✓ 完整使用指南.docx"
fi
echo ""
echo "📤 分享方式:"
echo "  1. 微信/企业微信: 直接发送 ZIP 文件"
echo "  2. 网盘: 上传到百度云/腾讯微云等"
echo "  3. 邮件: 作为附件发送"
echo "  4. 内网: 放到共享文件夹"
echo ""
echo "💡 使用说明:"
echo "  接收者只需:"
echo "    1. 解压 ZIP 文件"
echo "    2. 双击'启动坐姿监控.command'"
echo "    3. 首次运行会自动安装依赖"
echo ""
echo "🎉 祝分享顺利!"
echo ""
