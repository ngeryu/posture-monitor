#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
坐姿监控系统 - 基于摄像头的距离检测
实时监控人脸与屏幕的距离，超出安全范围时触发提醒
"""

import cv2
import numpy as np
import time
import os
import json
import requests
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

# ==================== 配置参数 ====================

# 距离阈值配置（单位：像素，需根据实际情况调整）
FACE_WIDTH_MIN = 200  # 人脸宽度最小值（太小=离太远）
FACE_WIDTH_MAX = 260  # 人脸宽度最大值（太大=离太近）

# 推荐的健康距离范围
OPTIMAL_FACE_WIDTH_MIN = 220  # 最佳距离下限
OPTIMAL_FACE_WIDTH_MAX = 240  # 最佳距离上限

# 提醒配置
WARNING_DURATION = 3  # 持续超标N秒后才提醒（避免误报）
WARNING_COOLDOWN = 10  # 提醒后冷却时间（秒）
WECOM_NOTIFY_DURATION = 30  # 距离异常持续N秒后发送企业微信通知

# 音频提醒（macOS系统命令）
ENABLE_AUDIO = True  # 是否启用语音提醒

# 企业微信通知配置
WECOM_WEBHOOK = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY_HERE"
ENABLE_WECOM = False  # 是否启用企业微信通知(需配置Webhook后改为True)

# 日志记录
ENABLE_LOG = True  # 是否记录不良姿势日志

# ==================== 全局变量 ====================

warning_start_time = None  # 超标开始时间
last_warning_time = 0  # 上次提醒时间
last_wecom_notify_time = 0  # 上次企业微信通知时间
abnormal_start_time = None  # 异常状态开始时间(用于企微通知)
posture_log = []  # 姿势记录


# ==================== 核心功能 ====================

def put_chinese_text(img, text, position, font_size=30, color=(255, 255, 255)):
    """在图像上绘制中文文字（使用PIL）"""
    # 转换为PIL格式
    img_pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(img_pil)
    
    # 尝试使用系统中文字体
    try:
        # macOS系统中文字体
        font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", font_size)
    except:
        try:
            # 备用字体
            font = ImageFont.truetype("/System/Library/Fonts/STHeiti Light.ttc", font_size)
        except:
            # 如果都失败,使用默认字体
            font = ImageFont.load_default()
    
    # 绘制文字
    draw.text(position, text, font=font, fill=color[::-1])  # BGR转RGB
    
    # 转回OpenCV格式
    return cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)


def get_face_cascade():
    """加载人脸检测模型（Haar Cascade）"""
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    if face_cascade.empty():
        raise Exception("无法加载人脸检测模型，请检查OpenCV安装")
    
    return face_cascade


def detect_face_distance(frame, face_cascade):
    """
    检测人脸并返回距离信息
    
    返回:
        face_width: 人脸宽度（像素）
        face_rect: 人脸矩形坐标 (x, y, w, h)
        status: 距离状态 ('optimal', 'too_close', 'too_far', 'no_face')
    """
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # 检测人脸
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(100, 100)
    )
    
    if len(faces) == 0:
        return None, None, 'no_face'
    
    # 取最大的人脸（假设是主要用户）
    largest_face = max(faces, key=lambda rect: rect[2] * rect[3])
    x, y, w, h = largest_face
    
    # 判断距离状态
    if w < FACE_WIDTH_MIN:
        status = 'too_far'
    elif w > FACE_WIDTH_MAX:
        status = 'too_close'
    elif OPTIMAL_FACE_WIDTH_MIN <= w <= OPTIMAL_FACE_WIDTH_MAX:
        status = 'optimal'
    else:
        status = 'suboptimal'
    
    return w, (x, y, w, h), status


def trigger_warning(status):
    """触发提醒（视觉+音频）"""
    global last_warning_time
    
    current_time = time.time()
    if current_time - last_warning_time < WARNING_COOLDOWN:
        return  # 冷却期内，不重复提醒
    
    if status == 'too_close':
        message = "请保持距离！你离屏幕太近了！"
        if ENABLE_AUDIO:
            os.system(f'say "{message}"')
        print(f"⚠️  {message}")
    
    elif status == 'too_far':
        message = "请调整坐姿！你离屏幕太远了！"
        if ENABLE_AUDIO:
            os.system(f'say "{message}"')
        print(f"⚠️  {message}")
    
    last_warning_time = current_time
    
    # 记录日志
    if ENABLE_LOG:
        log_entry = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'status': status
        }
        posture_log.append(log_entry)


def send_wecom_notification(status, duration, face_width=None):
    """发送企业微信通知"""
    global last_wecom_notify_time
    
    if not ENABLE_WECOM:
        return
    
    current_time = time.time()
    # 冷却时间：避免频繁通知（至少间隔5分钟）
    if current_time - last_wecom_notify_time < 300:
        return
    
    try:
        # 构建通知消息
        status_text = {
            'too_close': '❌ 距离异常 - 太近',
            'too_far': '❌ 距离异常 - 太远'
        }.get(status, '⚠️ 距离异常')
        
        current_time_str = datetime.now().strftime('%H:%M:%S')
        
        content = f"""### 🚨 坐姿提醒
> **状态**: {status_text}
> **持续时长**: {int(duration)}秒
> **触发时间**: {current_time_str}"""
        
        if face_width:
            content += f"\n> **人脸宽度**: {face_width}px"
            content += f"\n> **正常范围**: {OPTIMAL_FACE_WIDTH_MIN}-{OPTIMAL_FACE_WIDTH_MAX}px"
        
        content += "\n\n💡 请调整坐姿，保持健康距离！"
        
        # 发送请求
        data = {
            "msgtype": "markdown",
            "markdown": {
                "content": content
            }
        }
        
        response = requests.post(
            WECOM_WEBHOOK,
            json=data,
            headers={'Content-Type': 'application/json'},
            timeout=5
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('errcode') == 0:
                print(f"📱 企业微信通知已发送: {status_text}")
                last_wecom_notify_time = current_time
            else:
                print(f"⚠️ 企业微信通知失败: {result.get('errmsg')}")
        else:
            print(f"⚠️ 企业微信通知请求失败: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"⚠️ 发送企业微信通知时出错: {e}")


def draw_ui(frame, face_width, face_rect, status):
    """在画面上绘制UI提示"""
    h, w = frame.shape[:2]
    
    # 绘制人脸框
    if face_rect is not None:
        x, y, fw, fh = face_rect
        
        # 根据状态选择颜色和标签
        if status == 'optimal':
            color = (0, 255, 0)  # 绿色
            label = "距离正常"
        elif status == 'too_close':
            color = (0, 0, 255)  # 红色
            label = "距离异常-太近"
        elif status == 'too_far':
            color = (0, 165, 255)  # 橙色
            label = "距离异常-太远"
        else:
            color = (255, 255, 0)  # 黄色
            label = "距离警告"
        
        # 绘制人脸矩形
        cv2.rectangle(frame, (x, y), (x + fw, y + fh), color, 3)
        
        # 显示状态标签（使用中文绘制函数）
        frame = put_chinese_text(frame, label, (x, max(y - 40, 10)), 
                                font_size=28, color=color)
    
    # 绘制顶部信息栏
    info_bg = np.zeros((80, w, 3), dtype=np.uint8)
    info_bg[:] = (40, 40, 40)  # 深灰色背景
    
    # 显示距离监控信息
    if face_width is not None:
        # 使用中文绘制"距离监控"标题
        info_bg = put_chinese_text(info_bg, "距离监控", (10, 25), 
                                   font_size=24, color=(255, 255, 255))
        
        # 显示人脸宽度数值
        distance_text = f"Face Width: {face_width}px"
        cv2.putText(info_bg, distance_text, (150, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        # 距离条（可视化距离范围）
        bar_x = 10
        bar_y = 50
        bar_w = 400
        bar_h = 20
        
        # 绘制背景条
        cv2.rectangle(info_bg, (bar_x, bar_y), (bar_x + bar_w, bar_y + bar_h),
                     (80, 80, 80), -1)
        
        # 绘制安全区域（绿色）
        safe_start = int((OPTIMAL_FACE_WIDTH_MIN - FACE_WIDTH_MIN) / 
                        (FACE_WIDTH_MAX - FACE_WIDTH_MIN) * bar_w)
        safe_end = int((OPTIMAL_FACE_WIDTH_MAX - FACE_WIDTH_MIN) / 
                      (FACE_WIDTH_MAX - FACE_WIDTH_MIN) * bar_w)
        cv2.rectangle(info_bg, (bar_x + safe_start, bar_y),
                     (bar_x + safe_end, bar_y + bar_h), (0, 255, 0), -1)
        
        # 绘制当前位置（圆点）
        current_pos = int((face_width - FACE_WIDTH_MIN) / 
                         (FACE_WIDTH_MAX - FACE_WIDTH_MIN) * bar_w)
        current_pos = max(0, min(bar_w, current_pos))
        cv2.circle(info_bg, (bar_x + current_pos, bar_y + bar_h // 2),
                  8, (255, 255, 255), -1)
    else:
        info_bg = put_chinese_text(info_bg, "距离监控", (10, 25), 
                                   font_size=24, color=(255, 255, 255))
        info_bg = put_chinese_text(info_bg, "未检测到人脸", (150, 25), 
                                   font_size=20, color=(0, 0, 255))
    
    # 合并信息栏和视频帧
    frame_with_ui = np.vstack([info_bg, frame])
    
    return frame_with_ui


def save_log():
    """保存姿势日志到文件"""
    if not posture_log:
        return
    
    log_file = f"posture_log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(log_file, 'a', encoding='utf-8') as f:
        for entry in posture_log:
            f.write(f"{entry['timestamp']} - {entry['status']}\n")
    
    print(f"📝 日志已保存到: {log_file}")
    posture_log.clear()


# ==================== 主程序 ====================

def find_available_camera():
    """自动查找可用的摄像头"""
    print("🔍 正在搜索可用摄像头...")
    for index in range(10):  # 尝试0-9号摄像头
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            # 尝试读取一帧测试
            ret, frame = cap.read()
            if ret and frame is not None:
                print(f"✅ 找到可用摄像头: 设备索引 {index}")
                return cap, index
            cap.release()
    return None, -1


def main():
    """主函数：启动坐姿监控"""
    global warning_start_time, abnormal_start_time
    
    print("=" * 60)
    print("🎥 坐姿监控系统启动中...")
    print("=" * 60)
    print(f"📏 最佳距离: 人脸宽度 {OPTIMAL_FACE_WIDTH_MIN}-{OPTIMAL_FACE_WIDTH_MAX}px")
    print(f"⚠️  警告阈值: < {FACE_WIDTH_MIN}px (太远) / > {FACE_WIDTH_MAX}px (太近)")
    print(f"⏱️  持续 {WARNING_DURATION}秒 后触发提醒")
    print("=" * 60)
    print("按 'q' 键退出 | 按 's' 键截图")
    print()
    
    # 自动查找可用摄像头
    cap, camera_index = find_available_camera()
    
    if cap is None or not cap.isOpened():
        print("❌ 无法找到可用摄像头，请检查：")
        print("   1. 摄像头是否正常连接")
        print("   2. 是否有其他程序正在使用摄像头")
        print("   3. 系统设置中是否已授权摄像头权限")
        return
    
    # 设置分辨率
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    # 测试摄像头是否能读取画面
    print("📸 正在测试摄像头读取...")
    time.sleep(0.5)  # 给摄像头初始化时间
    ret, test_frame = cap.read()
    if not ret or test_frame is None:
        print("❌ 摄像头已打开但无法读取画面，请检查：")
        print("   1. 关闭其他使用摄像头的程序（FaceTime、Zoom、Teams等）")
        print("   2. 重新插拔摄像头（如果是外接摄像头）")
        print("   3. 重启电脑")
        cap.release()
        return
    
    # 加载人脸检测模型
    try:
        face_cascade = get_face_cascade()
    except Exception as e:
        print(f"❌ {e}")
        cap.release()
        return
    
    print(f"✅ 摄像头已启动(设备{camera_index})，开始监控...")
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("⚠️ 摄像头读取中断，尝试继续...")
                time.sleep(0.5)
                continue
            
            # 水平翻转（镜像效果）
            frame = cv2.flip(frame, 1)
            
            # 检测人脸距离
            face_width, face_rect, status = detect_face_distance(frame, face_cascade)
            
            # 判断是否需要提醒（3秒语音提醒）
            if status in ['too_close', 'too_far']:
                if warning_start_time is None:
                    warning_start_time = time.time()
                elif time.time() - warning_start_time >= WARNING_DURATION:
                    trigger_warning(status)
                    warning_start_time = None  # 重置计时
                
                # 企业微信通知（30秒持续异常）
                if abnormal_start_time is None:
                    abnormal_start_time = time.time()
                else:
                    abnormal_duration = time.time() - abnormal_start_time
                    if abnormal_duration >= WECOM_NOTIFY_DURATION:
                        send_wecom_notification(status, abnormal_duration, face_width)
                        abnormal_start_time = None  # 重置企微通知计时
            else:
                warning_start_time = None  # 距离正常，重置语音提醒计时
                abnormal_start_time = None  # 距离正常，重置企微通知计时
            
            # 绘制UI
            frame_with_ui = draw_ui(frame, face_width, face_rect, status)
            
            # 显示画面
            cv2.imshow('坐姿监控系统 1.0', frame_with_ui)
            
            # 键盘控制
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("\n👋 退出监控系统...")
                break
            elif key == ord('s'):
                # 截图保存
                filename = f"posture_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                cv2.imwrite(filename, frame_with_ui)
                print(f"📸 截图已保存: {filename}")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  检测到中断信号，正在退出...")
    
    finally:
        # 清理资源
        cap.release()
        cv2.destroyAllWindows()
        
        # 保存日志
        if ENABLE_LOG:
            save_log()
        
        print("\n✅ 监控系统已关闭")
        print(f"📊 本次会话记录了 {len(posture_log)} 次不良姿势")


if __name__ == "__main__":
    main()
