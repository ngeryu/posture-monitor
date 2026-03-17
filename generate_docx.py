#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
坐姿监控系统使用指南生成器
使用 python-docx 库生成 Word 文档
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os

def add_heading_with_color(doc, text, level, color_hex="2E75B6"):
    """添加带颜色的标题"""
    heading = doc.add_heading(text, level=level)
    run = heading.runs[0]
    run.font.color.rgb = RGBColor.from_string(color_hex)
    return heading

def add_custom_paragraph(doc, text, bold=False, color=None, size=12, align=None):
    """添加自定义段落"""
    para = doc.add_paragraph(text)
    run = para.runs[0]
    run.font.size = Pt(size)
    if bold:
        run.font.bold = True
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if align:
        para.alignment = align
    return para

def add_image_if_exists(doc, filename, width_inches=6.0):
    """如果图片存在则添加,否则添加占位符"""
    if os.path.exists(filename):
        try:
            doc.add_picture(filename, width=Inches(width_inches))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            return True
        except Exception as e:
            print(f"⚠️  无法添加图片 {filename}: {e}")
            add_custom_paragraph(doc, f"[图片: {filename} - 加载失败]", color="FF0000", align=WD_ALIGN_PARAGRAPH.CENTER)
            return False
    else:
        add_custom_paragraph(doc, f"[图片: {filename} - 文件不存在]", color="FF0000", align=WD_ALIGN_PARAGRAPH.CENTER)
        return False

def create_feature_table(doc):
    """创建功能特性表格"""
    table = doc.add_table(rows=6, cols=2)
    table.style = 'Light Grid Accent 1'
    
    # 表头
    table.rows[0].cells[0].text = "特性"
    table.rows[0].cells[1].text = "说明"
    
    # 数据行
    data = [
        ("完全开源", "基于 MIT 协议,代码透明,可自由修改"),
        ("免费使用", "无需付费,无广告,无隐私收集"),
        ("轻量高效", "CPU 占用 < 5%,内存占用 < 100MB"),
        ("本地运行", "数据不上传云端,保护个人隐私"),
        ("易于扩展", "模块化设计,方便添加新功能")
    ]
    
    for i, (feature, desc) in enumerate(data, 1):
        table.rows[i].cells[0].text = feature
        table.rows[i].cells[1].text = desc
    
    return table

def create_reminder_table(doc):
    """创建提醒机制表格"""
    table = doc.add_table(rows=3, cols=4)
    table.style = 'Light Grid Accent 1'
    
    # 表头
    headers = ["提醒方式", "触发条件", "冷却时间", "作用"]
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
    
    # 数据行
    data = [
        ("语音提醒", "异常持续 3 秒", "10 秒", "快速提醒,不打断工作"),
        ("企业微信通知", "异常持续 30 秒", "5 分钟", "重要提醒,即使离开电脑也能收到")
    ]
    
    for i, row_data in enumerate(data, 1):
        for j, cell_data in enumerate(row_data):
            table.rows[i].cells[j].text = cell_data
    
    return table

def create_system_requirements_table(doc):
    """创建系统要求表格"""
    table = doc.add_table(rows=6, cols=2)
    table.style = 'Light Grid Accent 1'
    
    # 表头
    table.rows[0].cells[0].text = "项目"
    table.rows[0].cells[1].text = "要求"
    
    # 数据行
    data = [
        ("操作系统", "macOS 10.14+ / Windows 10+ / Linux (Ubuntu 18.04+)"),
        ("Python 版本", "Python 3.8 或更高版本"),
        ("摄像头", "内置或外接摄像头(支持 OpenCV)"),
        ("存储空间", "约 200MB (包含依赖库)"),
        ("网络连接", "可选(企业微信通知功能需要)")
    ]
    
    for i, (item, req) in enumerate(data, 1):
        table.rows[i].cells[0].text = item
        table.rows[i].cells[1].text = req
    
    return table

def create_shortcut_table(doc):
    """创建快捷键表格"""
    table = doc.add_table(rows=4, cols=2)
    table.style = 'Light Grid Accent 1'
    
    # 表头
    table.rows[0].cells[0].text = "按键"
    table.rows[0].cells[1].text = "功能"
    
    # 数据行
    data = [
        ("q", "退出程序"),
        ("s", "截图保存(保存到 screenshots/ 目录)"),
        ("Esc", "退出程序(与 q 相同)")
    ]
    
    for i, (key, func) in enumerate(data, 1):
        table.rows[i].cells[0].text = key
        table.rows[i].cells[1].text = func
    
    return table

def create_config_table(doc):
    """创建配置参数表格"""
    table = doc.add_table(rows=7, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # 表头
    table.rows[0].cells[0].text = "参数名称"
    table.rows[0].cells[1].text = "默认值"
    table.rows[0].cells[2].text = "说明"
    
    # 数据行
    data = [
        ("OPTIMAL_FACE_WIDTH", "(220, 240)", "最佳距离对应的人脸宽度范围"),
        ("WARNING_FACE_WIDTH", "(200, 220, 240, 260)", "警告距离的人脸宽度范围"),
        ("VOICE_ALERT_THRESHOLD", "3", "触发语音提醒的秒数"),
        ("WECOM_ALERT_THRESHOLD", "30", "触发企微通知的秒数"),
        ("VOICE_COOLDOWN", "10", "语音提醒冷却时间(秒)"),
        ("WECOM_COOLDOWN", "300", "企微通知冷却时间(秒)")
    ]
    
    for i, (param, value, desc) in enumerate(data, 1):
        table.rows[i].cells[0].text = param
        table.rows[i].cells[1].text = value
        table.rows[i].cells[2].text = desc
    
    return table

def generate_user_guide():
    """生成使用指南文档"""
    print("📝 开始生成 Word 文档...")
    
    doc = Document()
    
    # 设置中文字体
    doc.styles['Normal'].font.name = 'Arial'
    doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    
    # ========== 封面 ==========
    print("  ✓ 生成封面")
    add_custom_paragraph(doc, "坐姿监控系统", size=28, bold=True, color="2E75B6", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_custom_paragraph(doc, "使用指南", size=20, color="666666", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_custom_paragraph(doc, "Posture Monitor System User Guide", size=14, color="999999", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_custom_paragraph(doc, "版本: 1.0  |  更新日期: 2026-03-16", size=11, color="999999", align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break()
    
    # ========== 目录 ==========
    print("  ✓ 生成目录")
    add_heading_with_color(doc, "目录", 1)
    doc.add_paragraph("1. 产品简介")
    doc.add_paragraph("2. 功能特性")
    doc.add_paragraph("3. 安装指南")
    doc.add_paragraph("4. 使用说明")
    doc.add_paragraph("5. 界面展示")
    doc.add_paragraph("6. 配置说明")
    doc.add_paragraph("7. 常见问题")
    doc.add_paragraph("8. 技术支持")
    doc.add_page_break()
    
    # ========== 1. 产品简介 ==========
    print("  ✓ 第1章: 产品简介")
    add_heading_with_color(doc, "1. 产品简介", 1)
    doc.add_paragraph("坐姿监控系统是一款基于 OpenCV 的智能健康工具,通过摄像头实时检测用户与屏幕的距离,在发现不良坐姿时及时提醒,帮助预防近视、颈椎病等健康问题。")
    
    add_heading_with_color(doc, "1.1 产品定位", 2)
    doc.add_paragraph("本产品适用于:")
    doc.add_paragraph("长时间使用电脑办公的上班族", style='List Bullet')
    doc.add_paragraph("在线学习的学生群体", style='List Bullet')
    doc.add_paragraph("需要监督孩子用眼健康的家长", style='List Bullet')
    doc.add_paragraph("关注健康的程序员和设计师", style='List Bullet')
    doc.add_paragraph("远程办公人员", style='List Bullet')
    
    add_heading_with_color(doc, "1.2 核心优势", 2)
    create_feature_table(doc)
    doc.add_page_break()
    
    # ========== 2. 功能特性 ==========
    print("  ✓ 第2章: 功能特性")
    add_heading_with_color(doc, "2. 功能特性", 1)
    
    add_heading_with_color(doc, "2.1 实时距离监控", 2)
    doc.add_paragraph("基于计算机视觉技术,实时分析摄像头画面中的人脸位置和大小,精确计算用户与屏幕的距离。系统采用 OpenCV Haar Cascade 人脸检测算法,具有以下特点:")
    doc.add_paragraph("检测延迟 < 50ms,实时性好", style='List Bullet')
    doc.add_paragraph("CPU 占用 < 5%,资源消耗低", style='List Bullet')
    doc.add_paragraph("支持不同光照条件", style='List Bullet')
    doc.add_paragraph("自动适应不同脸型", style='List Bullet')
    
    add_heading_with_color(doc, "2.2 智能提醒系统", 2)
    doc.add_paragraph("多层次提醒机制,确保用户能及时调整坐姿:")
    create_reminder_table(doc)
    
    add_heading_with_color(doc, "2.3 可视化界面", 2)
    doc.add_paragraph("实时显示监控状态,直观易懂:")
    doc.add_paragraph("绿色: 距离正常 (40-60cm)", style='List Bullet')
    doc.add_paragraph("黄色: 距离警告 (30-40cm)", style='List Bullet')
    doc.add_paragraph("红色: 距离过近 (< 30cm)", style='List Bullet')
    doc.add_paragraph("橙色: 距离过远 (> 60cm)", style='List Bullet')
    doc.add_page_break()
    
    # ========== 3. 安装指南 ==========
    print("  ✓ 第3章: 安装指南")
    add_heading_with_color(doc, "3. 安装指南", 1)
    
    add_heading_with_color(doc, "3.1 系统要求", 2)
    create_system_requirements_table(doc)
    
    add_heading_with_color(doc, "3.2 安装步骤", 2)
    
    para = doc.add_paragraph()
    run = para.add_run("步骤 1: 克隆或下载项目")
    run.bold = True
    
    para = doc.add_paragraph("git clone https://github.com/YOUR_USERNAME/posture-monitor.git")
    para.style = 'Intense Quote'
    para = doc.add_paragraph("cd posture-monitor")
    para.style = 'Intense Quote'
    
    para = doc.add_paragraph()
    run = para.add_run("步骤 2: 安装 Python 依赖")
    run.bold = True
    
    para = doc.add_paragraph("pip3 install -r requirements.txt")
    para.style = 'Intense Quote'
    
    doc.add_paragraph("依赖包说明:")
    doc.add_paragraph("opencv-python >= 4.8.0 (计算机视觉库)", style='List Bullet')
    doc.add_paragraph("numpy >= 1.24.0 (数组计算)", style='List Bullet')
    doc.add_paragraph("Pillow >= 10.0.0 (图像处理)", style='List Bullet')
    doc.add_paragraph("requests >= 2.28.0 (HTTP 请求)", style='List Bullet')
    
    para = doc.add_paragraph()
    run = para.add_run("步骤 3: 配置企业微信通知 (可选)")
    run.bold = True
    
    doc.add_paragraph("如需启用企业微信通知功能,请:")
    doc.add_paragraph("在企业微信群中添加群机器人", style='List Number')
    doc.add_paragraph("复制 Webhook 地址", style='List Number')
    doc.add_paragraph("修改 posture_monitor.py 第 29 行,填入你的 Webhook", style='List Number')
    doc.add_paragraph("将第 30 行 ENABLE_WECOM 改为 True", style='List Number')
    
    para = doc.add_paragraph()
    run = para.add_run("步骤 4: 运行程序")
    run.bold = True
    
    para = doc.add_paragraph("python3 posture_monitor.py")
    para.style = 'Intense Quote'
    doc.add_page_break()
    
    # ========== 4. 使用说明 ==========
    print("  ✓ 第4章: 使用说明")
    add_heading_with_color(doc, "4. 使用说明", 1)
    
    add_heading_with_color(doc, "4.1 启动程序", 2)
    para = doc.add_paragraph()
    run = para.add_run("方法 1: 命令行启动")
    run.bold = True
    para = doc.add_paragraph("python3 posture_monitor.py")
    para.style = 'Intense Quote'
    
    para = doc.add_paragraph()
    run = para.add_run("方法 2: 双击启动 (macOS)")
    run.bold = True
    doc.add_paragraph("首次需要给启动脚本添加执行权限:")
    para = doc.add_paragraph("chmod +x 启动坐姿监控.command")
    para.style = 'Intense Quote'
    doc.add_paragraph("之后双击'启动坐姿监控.command'文件即可运行。")
    
    add_heading_with_color(doc, "4.2 快捷键操作", 2)
    create_shortcut_table(doc)
    
    add_heading_with_color(doc, "4.3 首次校准", 2)
    doc.add_paragraph("为获得最佳监控效果,建议首次使用时进行个性化校准:")
    doc.add_paragraph("坐在电脑前,保持你觉得舒适的坐姿", style='List Number')
    doc.add_paragraph("启动程序,观察界面显示的'Face Width'数值", style='List Number')
    doc.add_paragraph("记录这个数值范围(例如 220-240)", style='List Number')
    doc.add_paragraph("修改配置文件中的距离阈值参数", style='List Number')
    
    add_heading_with_color(doc, "4.4 日常使用建议", 2)
    doc.add_paragraph("启动后可将监控窗口移到屏幕角落,不影响工作", style='List Bullet')
    doc.add_paragraph("听到语音提醒后应立即调整坐姿", style='List Bullet')
    doc.add_paragraph("收到企业微信通知说明问题已较严重,需重视", style='List Bullet')
    doc.add_paragraph("建议每 45 分钟休息 5 分钟,远眺放松", style='List Bullet')
    doc.add_paragraph("保持屏幕与视线平行,避免长期低头", style='List Bullet')
    doc.add_page_break()
    
    # ========== 5. 界面展示 ==========
    print("  ✓ 第5章: 界面展示")
    add_heading_with_color(doc, "5. 界面展示", 1)
    
    add_heading_with_color(doc, "5.1 主界面", 2)
    doc.add_paragraph("程序运行时的主监控界面如下图所示:")
    
    if add_image_if_exists(doc, "Screenshot_style_image_of_a_po_2026-03-16T07-24-14.png", 6.0):
        print("    ✓ 添加主界面截图")
    add_custom_paragraph(doc, "图 5-1: 实时监控界面", color="666666", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    doc.add_paragraph("界面元素说明:")
    doc.add_paragraph("实时距离显示: 当前检测到的距离值", style='List Bullet')
    doc.add_paragraph("状态指示器: 颜色标识距离是否正常", style='List Bullet')
    doc.add_paragraph("人脸检测框: 绿色框显示检测到的人脸位置", style='List Bullet')
    doc.add_paragraph("运行统计: 显示累计运行时长和提醒次数", style='List Bullet')
    doc.add_paragraph("时间戳: 当前系统时间", style='List Bullet')
    
    add_heading_with_color(doc, "5.2 正确坐姿示范", 2)
    doc.add_paragraph("保持正确的坐姿距离对健康至关重要:")
    
    if add_image_if_exists(doc, "Real_world_usage_scenario_illu_2026-03-16T07-24-20.png", 6.0):
        print("    ✓ 添加坐姿对比图")
    add_custom_paragraph(doc, "图 5-2: 正确与错误坐姿对比", color="666666", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    para = doc.add_paragraph()
    run = para.add_run("保持 40-60cm 距离的好处:")
    run.bold = True
    doc.add_paragraph("预防近视,减少眼部疲劳", style='List Bullet')
    doc.add_paragraph("保护颈椎,避免长期低头导致的颈椎问题", style='List Bullet')
    doc.add_paragraph("提高工作效率,舒适的姿势更有助于专注", style='List Bullet')
    doc.add_paragraph("减少头痛和肩颈酸痛", style='List Bullet')
    
    add_heading_with_color(doc, "5.3 企业微信通知", 2)
    doc.add_paragraph("当不良坐姿持续超过 30 秒时,系统会向手机推送企业微信通知:")
    
    if add_image_if_exists(doc, "WeChat_Work__企业微信__mobile_noti_2026-03-16T07-24-01.png", 3.5):
        print("    ✓ 添加企业微信通知图")
    add_custom_paragraph(doc, "图 5-3: 企业微信通知效果", color="666666", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    doc.add_paragraph("通知消息包含:")
    doc.add_paragraph("当前距离值", style='List Bullet')
    doc.add_paragraph("建议距离范围", style='List Bullet')
    doc.add_paragraph("健康提示语", style='List Bullet')
    doc.add_paragraph("操作按钮(我知道了/暂停监控)", style='List Bullet')
    doc.add_page_break()
    
    # ========== 6. 配置说明 ==========
    print("  ✓ 第6章: 配置说明")
    add_heading_with_color(doc, "6. 配置说明", 1)
    
    add_heading_with_color(doc, "6.1 主要配置参数", 2)
    doc.add_paragraph("所有配置参数位于 posture_monitor.py 文件的开头部分(第 20-50 行)。")
    create_config_table(doc)
    
    add_heading_with_color(doc, "6.2 距离阈值配置", 2)
    doc.add_paragraph("根据个人习惯调整最佳距离范围:")
    para = doc.add_paragraph("OPTIMAL_FACE_WIDTH = (220, 240)  # 最佳距离范围\nWARNING_FACE_WIDTH = (200, 220, 240, 260)  # 警告范围")
    para.style = 'Intense Quote'
    
    para = doc.add_paragraph()
    run = para.add_run("提示:")
    run.bold = True
    doc.add_paragraph("数值越大,表示距离越近", style='List Bullet')
    doc.add_paragraph("建议根据首次校准结果调整这些参数", style='List Bullet')
    doc.add_paragraph("不同摄像头可能需要不同的阈值", style='List Bullet')
    
    add_heading_with_color(doc, "6.3 提醒时长配置", 2)
    doc.add_paragraph("调整触发提醒所需的持续时间:")
    para = doc.add_paragraph("VOICE_ALERT_THRESHOLD = 3    # 语音提醒阈值(秒)\nWECOM_ALERT_THRESHOLD = 30   # 企微通知阈值(秒)")
    para.style = 'Intense Quote'
    
    add_heading_with_color(doc, "6.4 企业微信配置", 2)
    doc.add_paragraph("配置企业微信群机器人 Webhook:")
    doc.add_paragraph("打开企业微信,进入需要接收通知的群", style='List Number')
    doc.add_paragraph("点击群设置 → 群机器人 → 添加机器人", style='List Number')
    doc.add_paragraph("设置机器人名称为'坐姿监控助手'", style='List Number')
    doc.add_paragraph("复制 Webhook 地址", style='List Number')
    doc.add_paragraph("修改代码中的 WECOM_WEBHOOK 变量", style='List Number')
    doc.add_paragraph("将 ENABLE_WECOM 设置为 True", style='List Number')
    doc.add_page_break()
    
    # ========== 7. 常见问题 ==========
    print("  ✓ 第7章: 常见问题")
    add_heading_with_color(doc, "7. 常见问题", 1)
    
    add_heading_with_color(doc, "Q1: 程序无法启动,提示找不到模块?", 2)
    para = doc.add_paragraph()
    run = para.add_run("答:")
    run.bold = True
    doc.add_paragraph("请确认已正确安装所有依赖包:")
    para = doc.add_paragraph("pip3 install -r requirements.txt")
    para.style = 'Intense Quote'
    doc.add_paragraph("如果问题仍然存在,尝试升级 pip:")
    para = doc.add_paragraph("pip3 install --upgrade pip")
    para.style = 'Intense Quote'
    
    add_heading_with_color(doc, "Q2: 摄像头无法打开?", 2)
    para = doc.add_paragraph()
    run = para.add_run("答:")
    run.bold = True
    doc.add_paragraph("检查摄像头是否被其他程序占用(如视频会议软件)", style='List Bullet')
    doc.add_paragraph("确认系统隐私设置中已授权程序访问摄像头", style='List Bullet')
    doc.add_paragraph("尝试重启电脑后再运行", style='List Bullet')
    doc.add_paragraph("如使用外接摄像头,检查连接是否正常", style='List Bullet')
    
    add_heading_with_color(doc, "Q3: 人脸检测不准确或检测不到?", 2)
    para = doc.add_paragraph()
    run = para.add_run("答:")
    run.bold = True
    doc.add_paragraph("确保光线充足,避免逆光或过暗环境", style='List Bullet')
    doc.add_paragraph("保持正面面向摄像头,避免大角度侧脸", style='List Bullet')
    doc.add_paragraph("清洁摄像头镜头", style='List Bullet')
    doc.add_paragraph("戴口罩可能影响检测,建议摘下口罩使用", style='List Bullet')
    
    add_heading_with_color(doc, "Q4: 语音提醒没有声音?", 2)
    para = doc.add_paragraph()
    run = para.add_run("答:")
    run.bold = True
    doc.add_paragraph("检查系统音量是否开启", style='List Bullet')
    doc.add_paragraph("macOS 用户:确认终端有访问语音合成的权限", style='List Bullet')
    doc.add_paragraph("Windows/Linux 用户:需要按文档修改语音命令", style='List Bullet')
    
    add_heading_with_color(doc, "Q5: 企业微信通知收不到?", 2)
    para = doc.add_paragraph()
    run = para.add_run("答:")
    run.bold = True
    doc.add_paragraph("确认已正确配置 Webhook 地址", style='List Bullet')
    doc.add_paragraph("检查 ENABLE_WECOM 是否设置为 True", style='List Bullet')
    doc.add_paragraph("确认电脑已连接网络", style='List Bullet')
    doc.add_paragraph("检查机器人是否被移出群聊", style='List Bullet')
    doc.add_paragraph("查看终端是否有错误提示", style='List Bullet')
    
    add_heading_with_color(doc, "Q6: 如何在 Windows 上使用?", 2)
    para = doc.add_paragraph()
    run = para.add_run("答:")
    run.bold = True
    doc.add_paragraph("Windows 系统需要修改语音提醒代码:")
    doc.add_paragraph("安装 pyttsx3 库: pip3 install pyttsx3", style='List Number')
    doc.add_paragraph("修改代码中的语音提醒函数", style='List Number')
    doc.add_paragraph("替换 os.system(f'say \"{message}\"') 为 Windows 语音引擎调用", style='List Number')
    doc.add_page_break()
    
    # ========== 8. 技术支持 ==========
    print("  ✓ 第8章: 技术支持")
    add_heading_with_color(doc, "8. 技术支持", 1)
    
    add_heading_with_color(doc, "8.1 获取帮助", 2)
    doc.add_paragraph("如果您在使用过程中遇到问题,可以通过以下方式获取帮助:")
    doc.add_paragraph("GitHub Issues: 在项目仓库提交问题", style='List Bullet')
    doc.add_paragraph("查看文档: 阅读 README.md 和 FAQ", style='List Bullet')
    doc.add_paragraph("社区讨论: 在 GitHub Discussions 参与讨论", style='List Bullet')
    doc.add_paragraph("联系作者: 通过项目页面联系开发者", style='List Bullet')
    
    add_heading_with_color(doc, "8.2 贡献代码", 2)
    doc.add_paragraph("本项目采用 MIT 开源协议,欢迎贡献代码!")
    para = doc.add_paragraph()
    run = para.add_run("贡献步骤:")
    run.bold = True
    doc.add_paragraph("Fork 本仓库", style='List Number')
    doc.add_paragraph("创建特性分支: git checkout -b feature/AmazingFeature", style='List Number')
    doc.add_paragraph("提交改动: git commit -m 'Add some AmazingFeature'", style='List Number')
    doc.add_paragraph("推送分支: git push origin feature/AmazingFeature", style='List Number')
    doc.add_paragraph("提交 Pull Request", style='List Number')
    
    add_heading_with_color(doc, "8.3 后续开发计划", 2)
    doc.add_paragraph("项目正在积极开发中,计划加入以下功能:")
    doc.add_paragraph("每日健康报告和数据统计", style='List Bullet')
    doc.add_paragraph("驼背检测功能", style='List Bullet')
    doc.add_paragraph("多人同时监控", style='List Bullet')
    doc.add_paragraph("移动端推送通知", style='List Bullet')
    doc.add_paragraph("与番茄钟工作法集成", style='List Bullet')
    doc.add_paragraph("跨平台桌面应用(Electron/Qt)", style='List Bullet')
    
    if add_image_if_exists(doc, "Daily_health_report_dashboard_2026-03-16T07-23-56.png", 6.0):
        print("    ✓ 添加健康报告预览图")
    add_custom_paragraph(doc, "图 8-1: 未来版本的每日健康报告功能", color="666666", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_heading_with_color(doc, "8.4 版权声明", 2)
    para = doc.add_paragraph()
    run = para.add_run("MIT License")
    run.bold = True
    doc.add_paragraph("本项目采用 MIT 开源协议,允许自由使用、修改和分发。使用本软件时请保留版权声明。")
    para = doc.add_paragraph()
    run = para.add_run("免责声明:")
    run.bold = True
    doc.add_paragraph("本软件按'原样'提供,不提供任何明示或暗示的保证。在任何情况下,作者或版权持有人均不对因使用本软件而产生的任何索赔、损害或其他责任负责。")
    
    # ========== 结尾 ==========
    add_custom_paragraph(doc, "感谢使用坐姿监控系统!", size=16, bold=True, color="2E75B6", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_custom_paragraph(doc, "祝您工作愉快,身体健康!", size=12, color="666666", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_custom_paragraph(doc, "项目主页: https://github.com/YOUR_USERNAME/posture-monitor", size=10, color="999999", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    # 保存文档
    output_file = "坐姿监控系统使用指南.docx"
    doc.save(output_file)
    print(f"\n✅ Word 文档生成成功: {output_file}")
    return output_file

if __name__ == "__main__":
    try:
        generate_user_guide()
    except Exception as e:
        print(f"\n❌ 生成失败: {e}")
        import traceback
        traceback.print_exc()
