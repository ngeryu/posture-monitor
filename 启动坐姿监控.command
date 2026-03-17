#!/bin/bash
# 坐姿监控系统启动脚本
# 双击即可运行，无需IDE

cd "$(dirname "$0")"

echo "================================"
echo "🎥 启动坐姿监控系统..."
echo "================================"

# 检查是否已有进程运行
if pgrep -f "posture_monitor.py" > /dev/null; then
    echo "⚠️  检测到已有监控程序在运行"
    echo "是否关闭旧程序并重新启动? (y/n)"
    read -r answer
    if [ "$answer" = "y" ] || [ "$answer" = "Y" ]; then
        echo "🔄 关闭旧程序..."
        pkill -f posture_monitor.py
        sleep 1
    else
        echo "❌ 取消启动"
        exit 0
    fi
fi

# 启动新程序
echo "🚀 正在启动..."
python3 posture_monitor.py

echo ""
echo "✅ 程序已关闭"
echo "按任意键退出..."
read -n 1
