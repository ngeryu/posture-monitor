#!/bin/bash
# GitHub 仓库初始化脚本

echo "================================"
echo "🚀 初始化 GitHub 仓库"
echo "================================"
echo ""

cd "$(dirname "$0")"

# 检查是否已安装 git
if ! command -v git &> /dev/null; then
    echo "❌ 错误: 未找到 Git"
    echo "请先安装 Git: https://git-scm.com/downloads"
    exit 1
fi

# 检查是否已安装 gh (GitHub CLI)
if ! command -v gh &> /dev/null; then
    echo "⚠️  提示: 未找到 GitHub CLI (gh)"
    echo ""
    echo "GitHub CLI 可以帮你快速创建仓库。"
    echo "安装方法: brew install gh"
    echo ""
    echo "继续手动初始化? (y/n)"
    read -r answer
    if [ "$answer" != "y" ] && [ "$answer" != "Y" ]; then
        exit 0
    fi
    MANUAL_MODE=true
else
    MANUAL_MODE=false
fi

echo "📋 配置信息:"
echo "-----------------------------------"
read -p "仓库名称 (默认: posture-monitor): " REPO_NAME
REPO_NAME=${REPO_NAME:-posture-monitor}

read -p "仓库描述: " REPO_DESC
REPO_DESC=${REPO_DESC:-"智能坐姿监控系统 - 基于OpenCV的实时距离检测与提醒工具"}

read -p "设为私有仓库? (y/n, 默认: n): " IS_PRIVATE
IS_PRIVATE=${IS_PRIVATE:-n}

echo ""
echo "================================"
echo "📦 开始初始化..."
echo "================================"

# 初始化 Git 仓库
if [ ! -d ".git" ]; then
    echo "1️⃣  初始化 Git 仓库..."
    git init
    echo "✅ Git 仓库初始化完成"
else
    echo "⚠️  Git 仓库已存在,跳过初始化"
fi

# 添加文件
echo ""
echo "2️⃣  添加文件到暂存区..."
git add .
echo "✅ 文件添加完成"

# 首次提交
echo ""
echo "3️⃣  创建首次提交..."
git commit -m "Initial commit: 坐姿监控系统 v1.0

功能特性:
- 实时人脸距离检测(基于OpenCV)
- 智能提醒机制(语音+企业微信)
- 可视化界面(中文友好)
- 个性化配置(阈值/提醒时长)
- 日志记录与截图功能
"
echo "✅ 提交完成"

# 创建远程仓库
echo ""
echo "================================"
echo "4️⃣  创建 GitHub 远程仓库"
echo "================================"

if [ "$MANUAL_MODE" = true ]; then
    echo ""
    echo "📝 手动创建步骤:"
    echo "-----------------------------------"
    echo "1. 打开浏览器访问: https://github.com/new"
    echo "2. 仓库名称填写: ${REPO_NAME}"
    echo "3. 描述填写: ${REPO_DESC}"
    if [ "$IS_PRIVATE" = "y" ] || [ "$IS_PRIVATE" = "Y" ]; then
        echo "4. 选择: Private (私有)"
    else
        echo "4. 选择: Public (公开)"
    fi
    echo "5. 不要勾选 'Initialize this repository with:' 下的任何选项"
    echo "6. 点击 'Create repository'"
    echo ""
    echo "创建完成后,复制仓库的 HTTPS 地址(例如: https://github.com/username/${REPO_NAME}.git)"
    echo ""
    read -p "请粘贴你的仓库地址: " REPO_URL
    
    if [ -z "$REPO_URL" ]; then
        echo "❌ 未输入仓库地址,退出"
        exit 1
    fi
    
    git remote add origin "$REPO_URL"
    echo "✅ 远程仓库已关联: $REPO_URL"
else
    echo "使用 GitHub CLI 创建仓库..."
    
    if [ "$IS_PRIVATE" = "y" ] || [ "$IS_PRIVATE" = "Y" ]; then
        VISIBILITY="--private"
    else
        VISIBILITY="--public"
    fi
    
    gh repo create "$REPO_NAME" \
        --description "$REPO_DESC" \
        $VISIBILITY \
        --source=. \
        --remote=origin
    
    if [ $? -eq 0 ]; then
        echo "✅ GitHub 仓库创建成功"
    else
        echo "❌ 创建失败,请检查 GitHub CLI 登录状态: gh auth login"
        exit 1
    fi
fi

# 推送到远程
echo ""
echo "================================"
echo "5️⃣  推送代码到 GitHub"
echo "================================"
git branch -M main
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "================================"
    echo "🎉 成功!"
    echo "================================"
    echo ""
    
    # 获取远程仓库 URL
    REMOTE_URL=$(git remote get-url origin)
    REPO_URL=${REMOTE_URL%.git}
    REPO_URL=${REPO_URL/git@github.com:/https://github.com/}
    
    echo "📦 仓库地址: $REPO_URL"
    echo ""
    echo "📝 下一步操作:"
    echo "-----------------------------------"
    echo "1. 访问你的仓库页面"
    echo "2. 编辑 README.md,替换以下占位符:"
    echo "   - YOUR_USERNAME → 你的 GitHub 用户名"
    echo "   - YOUR_NAME → 你的名字"
    echo "   - your.email@example.com → 你的邮箱"
    echo ""
    echo "3. 可选: 添加 Topics 标签"
    echo "   建议标签: opencv, python, posture, health, monitoring"
    echo ""
    echo "4. 可选: 添加项目网站/文档链接"
    echo ""
    echo "5. 分享你的项目! 🎊"
    echo ""
else
    echo "❌ 推送失败"
    echo ""
    echo "可能的原因:"
    echo "1. 没有推送权限 → 检查 GitHub 登录状态"
    echo "2. 仓库已存在 → 使用其他名称"
    echo "3. 网络问题 → 检查网络连接"
    echo ""
    echo "手动推送命令:"
    echo "git push -u origin main"
fi
