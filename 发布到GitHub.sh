#!/bin/bash

# 坐姿监控系统 - GitHub发布脚本
# 使用方法: bash 发布到GitHub.sh

echo "🚀 坐姿监控系统 - GitHub发布助手"
echo "=================================="
echo ""

# 1. 检查Git配置
echo "📋 步骤1: 检查Git配置..."
git config user.name > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "⚠️  需要配置Git用户信息"
    echo ""
    echo "请输入你的GitHub用户名 (例如: zhangsan):"
    read git_username
    
    echo "请输入你的GitHub邮箱 (例如: zhangsan@example.com):"
    read git_email
    
    git config --global user.name "$git_username"
    git config --global user.email "$git_email"
    
    echo "✅ Git配置完成!"
    echo ""
fi

# 2. 提交代码
echo "📦 步骤2: 提交代码..."
git add .
git commit -m "feat: 首次发布坐姿监控系统 v1.0

✨ 功能特性:
- 实时人脸距离检测
- 3秒语音提醒
- 30秒企业微信通知
- 可视化界面展示
- 完整日志记录

📚 文档:
- README使用说明
- Word完整使用指南
- 9张宣传和使用场景图
- 分享指南文档

🎨 素材:
- 产品宣传图
- 功能演示截图
- 安装教程图
- 健康报告预览图"

echo "✅ 代码已提交!"
echo ""

# 3. 检查GitHub CLI
echo "🔍 步骤3: 检查GitHub CLI..."
if command -v gh &> /dev/null; then
    echo "✅ GitHub CLI已安装"
    
    # 检查是否已登录
    gh auth status &> /dev/null
    if [ $? -eq 0 ]; then
        echo "✅ 已登录GitHub"
        echo ""
        
        # 创建仓库并推送
        echo "📤 步骤4: 创建GitHub仓库并推送..."
        echo ""
        echo "即将创建公开仓库: posture-monitor"
        echo "按 Enter 继续,或 Ctrl+C 取消..."
        read
        
        gh repo create posture-monitor \
            --public \
            --source=. \
            --remote=origin \
            --push \
            --description "智能坐姿监控工具 | 实时检测距离,保护视力健康 | AI Posture Monitor"
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "🎉 发布成功!"
            echo ""
            echo "📍 仓库地址:"
            gh repo view --web
        else
            echo ""
            echo "❌ 发布失败,请检查错误信息"
        fi
    else
        echo "⚠️  请先登录GitHub:"
        echo "   运行: gh auth login"
        echo "   然后重新执行本脚本"
    fi
else
    echo "⚠️  未安装GitHub CLI"
    echo ""
    echo "方式A: 使用GitHub CLI (推荐)"
    echo "   1. 安装: brew install gh"
    echo "   2. 登录: gh auth login"
    echo "   3. 重新运行本脚本"
    echo ""
    echo "方式B: 手动创建仓库"
    echo "   1. 访问 https://github.com/new"
    echo "   2. 仓库名: posture-monitor"
    echo "   3. 选择'Public'公开仓库"
    echo "   4. 不要勾选任何初始化选项"
    echo "   5. 创建后,复制仓库URL"
    echo ""
    echo "请输入你的GitHub仓库URL (例如: https://github.com/username/posture-monitor.git):"
    echo "或按 Ctrl+C 取消,稍后手动操作"
    read repo_url
    
    if [ ! -z "$repo_url" ]; then
        echo ""
        echo "📤 步骤4: 推送到GitHub..."
        git remote add origin "$repo_url"
        git branch -M main
        git push -u origin main
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "🎉 推送成功!"
            echo ""
            echo "📍 访问你的仓库:"
            echo "   $repo_url"
            echo ""
            echo "🔧 后续操作:"
            echo "   1. 在GitHub仓库页面设置Description"
            echo "   2. 添加Topics标签: python, opencv, health, posture-monitor"
            echo "   3. 上传社交预览图: Settings → Social preview"
        else
            echo ""
            echo "❌ 推送失败,请检查错误信息"
        fi
    fi
fi

echo ""
echo "=================================="
echo "📚 更多分享方式请查看: 分享指南.md"
echo "=================================="
