"""
测试摄像头 - 增加预热时间
"""
import cv2
import time
import numpy as np

print("测试摄像头（带预热）...")
print("=" * 60)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ 无法打开摄像头")
    exit(1)

print("✅ 摄像头已打开，开始预热...")

# 预热：读取并丢弃前 30 帧
warmup_frames = 30
for i in range(warmup_frames):
    ret, frame = cap.read()
    if ret and frame is not None:
        print(f"   预热帧 {i+1}/{warmup_frames}", end='\r')
        time.sleep(0.03)

print(f"\n✅ 预热完成（丢弃了 {warmup_frames} 帧）")
print()

# 现在正式读取
print("开始正式读取帧...")
for i in range(5):
    ret, frame = cap.read()
    
    if not ret or frame is None:
        print(f"❌ 第 {i+1} 帧读取失败")
        continue
    
    mean_value = np.mean(frame)
    is_black = mean_value < 10
    
    print(f"✅ 第 {i+1} 帧:")
    print(f"   形状: {frame.shape}")
    print(f"   平均值: {mean_value:.2f}")
    print(f"   是否全黑: {'是 ❌' if is_black else '否 ✅'}")
    print(f"   最小/最大: {np.min(frame)}/{np.max(frame)}")
    
    # 保存帧
    filename = f"test_frame_warmup_{i+1}.jpg"
    cv2.imwrite(filename, frame)
    print(f"   📸 已保存到 {filename}")
    
    time.sleep(0.5)

cap.release()
print("\n✅ 测试完成")
print("\n请检查生成的图片文件，看看是否有非黑色的帧")
