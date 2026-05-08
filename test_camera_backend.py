import cv2
import sys

print("Testing camera backends...")
print(f"OpenCV version: {cv2.__version__}")
print()

# 测试不同的后端
backends = [
    ("CAP_ANY", cv2.CAP_ANY),
    ("CAP_DSHOW", cv2.CAP_DSHOW),
    ("CAP_MSMF", cv2.CAP_MSMF),
]

for name, backend in backends:
    print(f"\nTesting {name} (backend={backend})...")
    try:
        cap = cv2.VideoCapture(0, backend)
        is_opened = cap.isOpened()
        print(f"  Camera opened: {is_opened}")
        
        if is_opened:
            ret, frame = cap.read()
            print(f"  Frame captured: {ret}")
            if ret and frame is not None:
                print(f"  Frame shape: {frame.shape}")
                print(f"  ✅ SUCCESS - This backend works!")
            else:
                print(f"  ❌ FAILED - Cannot read frame")
        
        cap.release()
    except Exception as e:
        print(f"  ❌ ERROR: {e}")

print("\n" + "="*50)
print("Recommendation: Use the backend marked as SUCCESS above")
