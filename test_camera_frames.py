"""
详细测试摄像头帧捕获和显示
"""
import cv2
import time
import numpy as np

print("测试摄像头帧捕获...")
print("=" * 60)

# 使用 CAP_DSHOW 后端
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ 无法打开摄像头")
    exit(1)

print("✅ 摄像头已打开")
print(f"   后端: CAP_DSHOW")
print()

# 设置摄像头参数
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)

print("摄像头参数:")
print(f"   宽度: {cap.get(cv2.CAP_PROP_FRAME_WIDTH)}")
print(f"   高度: {cap.get(cv2.CAP_PROP_FRAME_HEIGHT)}")
print(f"   FPS: {cap.get(cv2.CAP_PROP_FPS)}")
print()

# 测试读取多帧
print("开始读取帧...")
frame_count = 0
start_time = time.time()

for i in range(10):
    ret, frame = cap.read()
    
    if not ret:
        print(f"❌ 第 {i+1} 帧读取失败")
        continue
    
    if frame is None:
        print(f"❌ 第 {i+1} 帧为 None")
        continue
    
    frame_count += 1
    
    # 检查帧内容
    mean_value = np.mean(frame)
    is_black = mean_value < 10
    
    print(f"✅ 第 {i+1} 帧:")
    print(f"   形状: {frame.shape}")
    print(f"   数据类型: {frame.dtype}")
    print(f"   平均值: {mean_value:.2f}")
    print(f"   是否全黑: {'是' if is_black else '否'}")
    print(f"   最小值: {np.min(frame)}, 最大值: {np.max(frame)}")
    
    # 保存第一帧用于检查
    if i == 0:
        cv2.imwrite("test_frame.jpg", frame)
        print(f"   📸 已保存第一帧到 test_frame.jpg")
    
    time.sleep(0.1)

elapsed_time = time.time() - start_time
fps = frame_count / elapsed_time if elapsed_time > 0 else 0

print()
print("=" * 60)
print(f"测试结果:")
print(f"   成功读取帧数: {frame_count}/10")
print(f"   总耗时: {elapsed_time:.2f} 秒")
print(f"   平均 FPS: {fps:.2f}")
print()

if frame_count > 0:
    print("✅ 摄像头工作正常，可以读取帧数据")
    print("   如果 GUI 仍然黑屏，问题在于 Qt 图像显示部分")
else:
    print("❌ 摄像头无法读取帧数据")

cap.release()
print("\n摄像头已释放")
