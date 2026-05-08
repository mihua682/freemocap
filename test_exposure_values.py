"""
测试不同的曝光值，找到适合你摄像头的最佳设置
"""
import cv2
import time
import numpy as np

print("测试不同曝光值...")
print("=" * 60)

exposure_values = [-1, 0, 50, 100, 150, 200, 250, -6]

for exposure in exposure_values:
    print(f"\n测试曝光值: {exposure}")
    print("-" * 40)
    
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    if not cap.isOpened():
        print("  ❌ 无法打开摄像头")
        continue
    
    # 设置曝光值
    cap.set(cv2.CAP_PROP_EXPOSURE, exposure)
    time.sleep(0.5)  # 等待摄像头调整
    
    # 读取几帧
    frames_read = 0
    total_brightness = 0
    
    for i in range(5):
        ret, frame = cap.read()
        if ret and frame is not None:
            frames_read += 1
            brightness = np.mean(frame)
            total_brightness += brightness
    
    if frames_read > 0:
        avg_brightness = total_brightness / frames_read
        print(f"  ✅ 成功读取 {frames_read}/5 帧")
        print(f"  📊 平均亮度: {avg_brightness:.2f}")
        
        if avg_brightness < 10:
            print(f"  ⚠️  画面太暗（可能黑屏）")
        elif avg_brightness < 50:
            print(f"  ⚠️  画面较暗")
        elif avg_brightness > 200:
            print(f"  ⚠️  画面过曝")
        else:
            print(f"  ✅ 亮度正常")
            
        # 保存一帧用于检查
        if exposure in [0, 100, -6]:  # 只保存几个关键值
            filename = f"test_exposure_{exposure}.jpg"
            cap.set(cv2.CAP_PROP_EXPOSURE, exposure)
            time.sleep(0.3)
            ret, frame = cap.read()
            if ret and frame is not None:
                cv2.imwrite(filename, frame)
                print(f"  📸 已保存到 {filename}")
    else:
        print(f"  ❌ 无法读取帧")
    
    cap.release()
    time.sleep(0.5)

print("\n" + "=" * 60)
print("测试完成！")
print("\n建议：")
print("1. 查看生成的图片文件，选择亮度合适的曝光值")
print("2. 将选定的曝光值设置到 camera_config.py 中")
print("3. 通常 100-200 是比较安全的范围")
