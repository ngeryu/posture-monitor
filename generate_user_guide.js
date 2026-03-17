const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, 
        ImageRun, AlignmentType, HeadingLevel, BorderStyle, WidthType, 
        ShadingType, PageBreak, LevelFormat, ExternalHyperlink } = require('docx');
const fs = require('fs');
const path = require('path');

// 页面尺寸设置 (US Letter)
const PAGE_WIDTH = 12240;  // 8.5 inches
const PAGE_HEIGHT = 15840; // 11 inches
const MARGIN = 1440;       // 1 inch
const CONTENT_WIDTH = PAGE_WIDTH - (MARGIN * 2); // 9360

// 创建文档
const doc = new Document({
  styles: {
    default: {
      document: {
        run: { font: "Arial", size: 24 } // 12pt
      }
    },
    paragraphStyles: [
      {
        id: "Heading1",
        name: "Heading 1",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { size: 32, bold: true, font: "Arial", color: "2E75B6" },
        paragraph: { spacing: { before: 360, after: 240 }, outlineLevel: 0 }
      },
      {
        id: "Heading2",
        name: "Heading 2",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { size: 28, bold: true, font: "Arial", color: "2E75B6" },
        paragraph: { spacing: { before: 240, after: 180 }, outlineLevel: 1 }
      },
      {
        id: "Heading3",
        name: "Heading 3",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { size: 26, bold: true, font: "Arial" },
        paragraph: { spacing: { before: 180, after: 120 }, outlineLevel: 2 }
      }
    ]
  },
  
  numbering: {
    config: [
      {
        reference: "bullet-list",
        levels: [
          {
            level: 0,
            format: LevelFormat.BULLET,
            text: "•",
            alignment: AlignmentType.LEFT,
            style: {
              paragraph: { indent: { left: 720, hanging: 360 } }
            }
          }
        ]
      },
      {
        reference: "number-list",
        levels: [
          {
            level: 0,
            format: LevelFormat.DECIMAL,
            text: "%1.",
            alignment: AlignmentType.LEFT,
            style: {
              paragraph: { indent: { left: 720, hanging: 360 } }
            }
          }
        ]
      }
    ]
  },

  sections: [{
    properties: {
      page: {
        size: { width: PAGE_WIDTH, height: PAGE_HEIGHT },
        margin: { top: MARGIN, right: MARGIN, bottom: MARGIN, left: MARGIN }
      }
    },
    children: [
      // 封面
      new Paragraph({
        children: [new TextRun({
          text: "坐姿监控系统",
          size: 56,
          bold: true,
          color: "2E75B6"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { before: 3600, after: 480 }
      }),
      
      new Paragraph({
        children: [new TextRun({
          text: "使用指南",
          size: 40,
          color: "666666"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 240 }
      }),
      
      new Paragraph({
        children: [new TextRun({
          text: "Posture Monitor System User Guide",
          size: 28,
          color: "999999",
          italics: true
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 1440 }
      }),
      
      new Paragraph({
        children: [new TextRun({
          text: "版本: 1.0  |  更新日期: 2026-03-16",
          size: 22,
          color: "999999"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 2880 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 目录
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("目录")]
      }),
      
      new Paragraph({
        children: [new TextRun("1. 产品简介 ....................................... 3")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("2. 功能特性 ....................................... 4")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("3. 安装指南 ....................................... 6")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("4. 使用说明 ....................................... 8")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("5. 界面展示 ...................................... 10")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("6. 配置说明 ...................................... 12")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("7. 常见问题 ...................................... 14")],
        spacing: { after: 120 }
      }),
      new Paragraph({
        children: [new TextRun("8. 技术支持 ...................................... 16")],
        spacing: { after: 120 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 1. 产品简介
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("1. 产品简介")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "坐姿监控系统是一款基于 OpenCV 的智能健康工具,通过摄像头实时检测用户与屏幕的距离,在发现不良坐姿时及时提醒,帮助预防近视、颈椎病等健康问题。",
          size: 24
        })],
        spacing: { after: 240 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("1.1 产品定位")]
      }),

      new Paragraph({
        children: [new TextRun("本产品适用于:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("长时间使用电脑办公的上班族")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("在线学习的学生群体")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("需要监督孩子用眼健康的家长")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("关注健康的程序员和设计师")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("远程办公人员")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("1.2 核心优势")]
      }),

      createFeatureTable(),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 2. 功能特性
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("2. 功能特性")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("2.1 实时距离监控")]
      }),

      new Paragraph({
        children: [new TextRun("基于计算机视觉技术,实时分析摄像头画面中的人脸位置和大小,精确计算用户与屏幕的距离。系统采用 OpenCV Haar Cascade 人脸检测算法,具有以下特点:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("检测延迟 < 50ms,实时性好")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("CPU 占用 < 5%,资源消耗低")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("支持不同光照条件")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("自动适应不同脸型")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("2.2 智能提醒系统")]
      }),

      new Paragraph({
        children: [new TextRun("多层次提醒机制,确保用户能及时调整坐姿:")],
        spacing: { after: 180 }
      }),

      createReminderTable(),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("2.3 可视化界面")]
      }),

      new Paragraph({
        children: [new TextRun("实时显示监控状态,直观易懂:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "绿色: 距离正常 (40-60cm)",
          color: "00AA00"
        })]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "黄色: 距离警告 (30-40cm)",
          color: "FFAA00"
        })]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "红色: 距离过近 (< 30cm)",
          color: "FF0000"
        })]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "橙色: 距离过远 (> 60cm)",
          color: "FF6600"
        })],
        spacing: { after: 240 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 3. 安装指南
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("3. 安装指南")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("3.1 系统要求")]
      }),

      createSystemRequirementsTable(),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("3.2 安装步骤")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "步骤 1: 克隆或下载项目",
          bold: true
        })],
        spacing: { before: 240, after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "git clone https://github.com/YOUR_USERNAME/posture-monitor.git",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "cd posture-monitor",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "步骤 2: 安装 Python 依赖",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "pip3 install -r requirements.txt",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 180 }
      }),

      new Paragraph({
        children: [new TextRun("依赖包说明:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("opencv-python >= 4.8.0 (计算机视觉库)")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("numpy >= 1.24.0 (数组计算)")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Pillow >= 10.0.0 (图像处理)")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("requests >= 2.28.0 (HTTP 请求)")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "步骤 3: 配置企业微信通知 (可选)",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("如需启用企业微信通知功能,请:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("在企业微信群中添加群机器人")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("复制 Webhook 地址")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("修改 posture_monitor.py 第 29 行,填入你的 Webhook")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("将第 30 行 ENABLE_WECOM 改为 True")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "步骤 4: 运行程序",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "python3 posture_monitor.py",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 240 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 4. 使用说明
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("4. 使用说明")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("4.1 启动程序")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "方法 1: 命令行启动",
          bold: true
        })],
        spacing: { before: 180, after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "python3 posture_monitor.py",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "方法 2: 双击启动 (macOS)",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("首次需要给启动脚本添加执行权限:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "chmod +x 启动坐姿监控.command",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("之后双击 "启动坐姿监控.command" 文件即可运行。")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("4.2 快捷键操作")]
      }),

      createShortcutTable(),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("4.3 首次校准")]
      }),

      new Paragraph({
        children: [new TextRun("为获得最佳监控效果,建议首次使用时进行个性化校准:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("坐在电脑前,保持你觉得舒适的坐姿")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("启动程序,观察界面显示的 "Face Width" 数值")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("记录这个数值范围(例如 220-240)")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("修改配置文件中的距离阈值参数")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("4.4 日常使用建议")]
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("启动后可将监控窗口移到屏幕角落,不影响工作")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("听到语音提醒后应立即调整坐姿")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("收到企业微信通知说明问题已较严重,需重视")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("建议每 45 分钟休息 5 分钟,远眺放松")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("保持屏幕与视线平行,避免长期低头")],
        spacing: { after: 240 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 5. 界面展示
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("5. 界面展示")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("5.1 主界面")]
      }),

      new Paragraph({
        children: [new TextRun("程序运行时的主监控界面如下图所示:")],
        spacing: { after: 180 }
      }),

      // 插入主界面截图
      createImageParagraph("Screenshot_style_image_of_a_po_2026-03-16T07-24-14.png", 600, 600),

      new Paragraph({
        children: [new TextRun({
          text: "图 5-1: 实时监控界面",
          italics: true,
          color: "666666"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun("界面元素说明:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("实时距离显示: 当前检测到的距离值")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("状态指示器: 颜色标识距离是否正常")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("人脸检测框: 绿色框显示检测到的人脸位置")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("运行统计: 显示累计运行时长和提醒次数")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("时间戳: 当前系统时间")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("5.2 正确坐姿示范")]
      }),

      new Paragraph({
        children: [new TextRun("保持正确的坐姿距离对健康至关重要:")],
        spacing: { after: 180 }
      }),

      // 插入坐姿对比图
      createImageParagraph("Real_world_usage_scenario_illu_2026-03-16T07-24-20.png", 600, 400),

      new Paragraph({
        children: [new TextRun({
          text: "图 5-2: 正确与错误坐姿对比",
          italics: true,
          color: "666666"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "保持 40-60cm 距离的好处:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("预防近视,减少眼部疲劳")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("保护颈椎,避免长期低头导致的颈椎问题")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("提高工作效率,舒适的姿势更有助于专注")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("减少头痛和肩颈酸痛")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("5.3 企业微信通知")]
      }),

      new Paragraph({
        children: [new TextRun("当不良坐姿持续超过 30 秒时,系统会向手机推送企业微信通知:")],
        spacing: { after: 180 }
      }),

      // 插入企业微信通知图
      createImageParagraph("WeChat_Work__企业微信__mobile_noti_2026-03-16T07-24-01.png", 350, 600),

      new Paragraph({
        children: [new TextRun({
          text: "图 5-3: 企业微信通知效果",
          italics: true,
          color: "666666"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun("通知消息包含:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("当前距离值")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("建议距离范围")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("健康提示语")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("操作按钮(我知道了/暂停监控)")],
        spacing: { after: 240 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 6. 配置说明
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("6. 配置说明")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("6.1 主要配置参数")]
      }),

      new Paragraph({
        children: [new TextRun("所有配置参数位于 posture_monitor.py 文件的开头部分(第 20-50 行)。")],
        spacing: { after: 180 }
      }),

      createConfigTable(),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("6.2 距离阈值配置")]
      }),

      new Paragraph({
        children: [new TextRun("根据个人习惯调整最佳距离范围:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "OPTIMAL_FACE_WIDTH = (220, 240)  # 最佳距离范围\nWARNING_FACE_WIDTH = (200, 220, 240, 260)  # 警告范围",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "提示:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("数值越大,表示距离越近")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("建议根据首次校准结果调整这些参数")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("不同摄像头可能需要不同的阈值")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("6.3 提醒时长配置")]
      }),

      new Paragraph({
        children: [new TextRun("调整触发提醒所需的持续时间:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "VOICE_ALERT_THRESHOLD = 3    # 语音提醒阈值(秒)\nWECOM_ALERT_THRESHOLD = 30   # 企微通知阈值(秒)",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 240 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("6.4 企业微信配置")]
      }),

      new Paragraph({
        children: [new TextRun("配置企业微信群机器人 Webhook:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("打开企业微信,进入需要接收通知的群")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("点击群设置 → 群机器人 → 添加机器人")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("设置机器人名称为"坐姿监控助手"")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("复制 Webhook 地址")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("修改代码中的 WECOM_WEBHOOK 变量")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("将 ENABLE_WECOM 设置为 True")],
        spacing: { after: 240 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 7. 常见问题
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("7. 常见问题")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("Q1: 程序无法启动,提示找不到模块?")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "答:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("请确认已正确安装所有依赖包:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "pip3 install -r requirements.txt",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 180 }
      }),

      new Paragraph({
        children: [new TextRun("如果问题仍然存在,尝试升级 pip:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "pip3 install --upgrade pip",
          font: "Courier New",
          shading: { fill: "F5F5F5", type: ShadingType.CLEAR }
        })],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("Q2: 摄像头无法打开?")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "答:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("检查摄像头是否被其他程序占用(如视频会议软件)")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("确认系统隐私设置中已授权程序访问摄像头")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("尝试重启电脑后再运行")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("如使用外接摄像头,检查连接是否正常")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("Q3: 人脸检测不准确或检测不到?")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "答:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("确保光线充足,避免逆光或过暗环境")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("保持正面面向摄像头,避免大角度侧脸")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("清洁摄像头镜头")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("戴口罩可能影响检测,建议摘下口罩使用")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("Q4: 语音提醒没有声音?")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "答:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("检查系统音量是否开启")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("macOS 用户:确认终端有访问语音合成的权限")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("Windows/Linux 用户:需要按文档修改语音命令")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("Q5: 企业微信通知收不到?")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "答:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("确认已正确配置 Webhook 地址")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("检查 ENABLE_WECOM 是否设置为 True")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("确认电脑已连接网络")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("检查机器人是否被移出群聊")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("查看终端是否有错误提示")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("Q6: 如何在 Windows 上使用?")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "答:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("Windows 系统需要修改语音提醒代码:")],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("安装 pyttsx3 库: pip3 install pyttsx3")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("修改代码中的语音提醒函数")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("替换 os.system(f'say \"{message}\"') 为 Windows 语音引擎调用")],
        spacing: { after: 240 }
      }),

      // 分页
      new Paragraph({ children: [new PageBreak()] }),

      // 8. 技术支持
      new Paragraph({
        heading: HeadingLevel.HEADING_1,
        children: [new TextRun("8. 技术支持")]
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.1 获取帮助")]
      }),

      new Paragraph({
        children: [new TextRun("如果您在使用过程中遇到问题,可以通过以下方式获取帮助:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "GitHub Issues: ",
          bold: true
        }), new TextRun("在项目仓库提交问题")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "查看文档: ",
          bold: true
        }), new TextRun("阅读 README.md 和 FAQ")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "社区讨论: ",
          bold: true
        }), new TextRun("在 GitHub Discussions 参与讨论")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun({
          text: "联系作者: ",
          bold: true
        }), new TextRun("通过项目页面联系开发者")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.2 贡献代码")]
      }),

      new Paragraph({
        children: [new TextRun("本项目采用 MIT 开源协议,欢迎贡献代码!")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "贡献步骤:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("Fork 本仓库")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("创建特性分支: git checkout -b feature/AmazingFeature")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("提交改动: git commit -m 'Add some AmazingFeature'")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("推送分支: git push origin feature/AmazingFeature")]
      }),
      new Paragraph({
        numbering: { reference: "number-list", level: 0 },
        children: [new TextRun("提交 Pull Request")],
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.3 后续开发计划")]
      }),

      new Paragraph({
        children: [new TextRun("项目正在积极开发中,计划加入以下功能:")],
        spacing: { after: 180 }
      }),

      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("每日健康报告和数据统计")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("驼背检测功能")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("多人同时监控")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("移动端推送通知")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("与番茄钟工作法集成")]
      }),
      new Paragraph({
        numbering: { reference: "bullet-list", level: 0 },
        children: [new TextRun("跨平台桌面应用(Electron/Qt)")],
        spacing: { after: 360 }
      }),

      // 插入未来功能预览图
      createImageParagraph("Daily_health_report_dashboard_2026-03-16T07-23-56.png", 600, 400),

      new Paragraph({
        children: [new TextRun({
          text: "图 8-1: 未来版本的每日健康报告功能",
          italics: true,
          color: "666666"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 360 }
      }),

      new Paragraph({
        heading: HeadingLevel.HEADING_2,
        children: [new TextRun("8.4 版权声明")]
      }),

      new Paragraph({
        children: [new TextRun({
          text: "MIT License",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("本项目采用 MIT 开源协议,允许自由使用、修改和分发。使用本软件时请保留版权声明。")],
        spacing: { after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "免责声明:",
          bold: true
        })],
        spacing: { after: 120 }
      }),

      new Paragraph({
        children: [new TextRun("本软件按"原样"提供,不提供任何明示或暗示的保证。在任何情况下,作者或版权持有人均不对因使用本软件而产生的任何索赔、损害或其他责任负责。")],
        spacing: { after: 360 }
      }),

      // 结尾
      new Paragraph({
        children: [new TextRun({
          text: "感谢使用坐姿监控系统!",
          size: 32,
          bold: true,
          color: "2E75B6"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { before: 720, after: 240 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "祝您工作愉快,身体健康!",
          size: 24,
          color: "666666"
        })],
        alignment: AlignmentType.CENTER,
        spacing: { after: 1440 }
      }),

      new Paragraph({
        children: [new TextRun({
          text: "项目主页: https://github.com/YOUR_USERNAME/posture-monitor",
          size: 20,
          color: "999999"
        })],
        alignment: AlignmentType.CENTER
      })
    ]
  }]
});

// 辅助函数: 创建功能特性表格
function createFeatureTable() {
  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };
  
  return new Table({
    width: { size: CONTENT_WIDTH, type: WidthType.DXA },
    columnWidths: [2800, 6560],
    rows: [
      new TableRow({
        children: [
          new TableCell({
            borders,
            width: { size: 2800, type: WidthType.DXA },
            shading: { fill: "2E75B6", type: ShadingType.CLEAR },
            margins: { top: 100, bottom: 100, left: 120, right: 120 },
            children: [new Paragraph({
              children: [new TextRun({ text: "特性", bold: true, color: "FFFFFF" })],
              alignment: AlignmentType.CENTER
            })]
          }),
          new TableCell({
            borders,
            width: { size: 6560, type: WidthType.DXA },
            shading: { fill: "2E75B6", type: ShadingType.CLEAR },
            margins: { top: 100, bottom: 100, left: 120, right: 120 },
            children: [new Paragraph({
              children: [new TextRun({ text: "说明", bold: true, color: "FFFFFF" })],
              alignment: AlignmentType.CENTER
            })]
          })
        ]
      }),
      createTableRow("完全开源", "基于 MIT 协议,代码透明,可自由修改", borders),
      createTableRow("免费使用", "无需付费,无广告,无隐私收集", borders),
      createTableRow("轻量高效", "CPU 占用 < 5%,内存占用 < 100MB", borders),
      createTableRow("本地运行", "数据不上传云端,保护个人隐私", borders),
      createTableRow("易于扩展", "模块化设计,方便添加新功能", borders)
    ]
  });
}

// 辅助函数: 创建提醒机制表格
function createReminderTable() {
  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };
  
  return new Table({
    width: { size: CONTENT_WIDTH, type: WidthType.DXA },
    columnWidths: [2200, 2200, 2200, 2760],
    rows: [
      new TableRow({
        children: [
          createHeaderCell("提醒方式", 2200, borders),
          createHeaderCell("触发条件", 2200, borders),
          createHeaderCell("冷却时间", 2200, borders),
          createHeaderCell("作用", 2760, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("语音提醒", 2200, borders),
          createDataCell("异常持续 3 秒", 2200, borders),
          createDataCell("10 秒", 2200, borders),
          createDataCell("快速提醒,不打断工作", 2760, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("企业微信通知", 2200, borders),
          createDataCell("异常持续 30 秒", 2200, borders),
          createDataCell("5 分钟", 2200, borders),
          createDataCell("重要提醒,即使离开电脑也能收到", 2760, borders)
        ]
      })
    ]
  });
}

// 辅助函数: 创建系统要求表格
function createSystemRequirementsTable() {
  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };
  
  return new Table({
    width: { size: CONTENT_WIDTH, type: WidthType.DXA },
    columnWidths: [2800, 6560],
    rows: [
      new TableRow({
        children: [
          createHeaderCell("项目", 2800, borders),
          createHeaderCell("要求", 6560, borders)
        ]
      }),
      createTableRow("操作系统", "macOS 10.14+ / Windows 10+ / Linux (Ubuntu 18.04+)", borders),
      createTableRow("Python 版本", "Python 3.8 或更高版本", borders),
      createTableRow("摄像头", "内置或外接摄像头(支持 OpenCV)", borders),
      createTableRow("存储空间", "约 200MB (包含依赖库)", borders),
      createTableRow("网络连接", "可选(企业微信通知功能需要)", borders)
    ]
  });
}

// 辅助函数: 创建快捷键表格
function createShortcutTable() {
  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };
  
  return new Table({
    width: { size: CONTENT_WIDTH, type: WidthType.DXA },
    columnWidths: [2800, 6560],
    rows: [
      new TableRow({
        children: [
          createHeaderCell("按键", 2800, borders),
          createHeaderCell("功能", 6560, borders)
        ]
      }),
      createTableRow("q", "退出程序", borders),
      createTableRow("s", "截图保存(保存到 screenshots/ 目录)", borders),
      createTableRow("Esc", "退出程序(与 q 相同)", borders)
    ]
  });
}

// 辅助函数: 创建配置参数表格
function createConfigTable() {
  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };
  
  return new Table({
    width: { size: CONTENT_WIDTH, type: WidthType.DXA },
    columnWidths: [2800, 3120, 3440],
    rows: [
      new TableRow({
        children: [
          createHeaderCell("参数名称", 2800, borders),
          createHeaderCell("默认值", 3120, borders),
          createHeaderCell("说明", 3440, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("OPTIMAL_FACE_WIDTH", 2800, borders),
          createDataCell("(220, 240)", 3120, borders),
          createDataCell("最佳距离对应的人脸宽度范围", 3440, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("WARNING_FACE_WIDTH", 2800, borders),
          createDataCell("(200, 220, 240, 260)", 3120, borders),
          createDataCell("警告距离的人脸宽度范围", 3440, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("VOICE_ALERT_THRESHOLD", 2800, borders),
          createDataCell("3", 3120, borders),
          createDataCell("触发语音提醒的秒数", 3440, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("WECOM_ALERT_THRESHOLD", 2800, borders),
          createDataCell("30", 3120, borders),
          createDataCell("触发企微通知的秒数", 3440, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("VOICE_COOLDOWN", 2800, borders),
          createDataCell("10", 3120, borders),
          createDataCell("语音提醒冷却时间(秒)", 3440, borders)
        ]
      }),
      new TableRow({
        children: [
          createDataCell("WECOM_COOLDOWN", 2800, borders),
          createDataCell("300", 3120, borders),
          createDataCell("企微通知冷却时间(秒)", 3440, borders)
        ]
      })
    ]
  });
}

// 辅助函数: 创建表格行
function createTableRow(col1Text, col2Text, borders) {
  return new TableRow({
    children: [
      new TableCell({
        borders,
        width: { size: 2800, type: WidthType.DXA },
        margins: { top: 80, bottom: 80, left: 120, right: 120 },
        children: [new Paragraph({ children: [new TextRun(col1Text)] })]
      }),
      new TableCell({
        borders,
        width: { size: 6560, type: WidthType.DXA },
        margins: { top: 80, bottom: 80, left: 120, right: 120 },
        children: [new Paragraph({ children: [new TextRun(col2Text)] })]
      })
    ]
  });
}

// 辅助函数: 创建表头单元格
function createHeaderCell(text, width, borders) {
  return new TableCell({
    borders,
    width: { size: width, type: WidthType.DXA },
    shading: { fill: "2E75B6", type: ShadingType.CLEAR },
    margins: { top: 100, bottom: 100, left: 120, right: 120 },
    children: [new Paragraph({
      children: [new TextRun({ text: text, bold: true, color: "FFFFFF" })],
      alignment: AlignmentType.CENTER
    })]
  });
}

// 辅助函数: 创建数据单元格
function createDataCell(text, width, borders) {
  return new TableCell({
    borders,
    width: { size: width, type: WidthType.DXA },
    margins: { top: 80, bottom: 80, left: 120, right: 120 },
    children: [new Paragraph({ children: [new TextRun(text)] })]
  });
}

// 辅助函数: 创建图片段落
function createImageParagraph(filename, width, height) {
  const imagePath = path.join(__dirname, filename);
  
  // 检查文件是否存在
  if (!fs.existsSync(imagePath)) {
    return new Paragraph({
      children: [new TextRun({
        text: `[图片: ${filename} - 请确保图片文件在同一目录下]`,
        color: "FF0000",
        italics: true
      })],
      alignment: AlignmentType.CENTER,
      spacing: { after: 240 }
    });
  }

  // 获取文件扩展名
  const ext = path.extname(filename).substring(1).toLowerCase();
  const type = ext === 'jpg' ? 'jpeg' : ext;

  return new Paragraph({
    children: [new ImageRun({
      type: type,
      data: fs.readFileSync(imagePath),
      transformation: { width: width, height: height },
      altText: { title: filename, description: filename, name: filename }
    })],
    alignment: AlignmentType.CENTER,
    spacing: { after: 120 }
  });
}

// 生成文档
Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync("坐姿监控系统使用指南.docx", buffer);
  console.log("✅ Word 文档生成成功: 坐姿监控系统使用指南.docx");
}).catch(err => {
  console.error("❌ 生成失败:", err);
});
