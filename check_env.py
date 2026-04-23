# -*- coding: utf-8 -*-
"""
Environment Setup Check
Kiểm tra đầy đủ môi trường cho Flappy Hero
"""
import sys

def check_package(name, import_name=None):
    """Kiểm tra xem package đã cài chưa"""
    if import_name is None:
        import_name = name
    
    try:
        module = __import__(import_name)
        version = getattr(module, '__version__', 'unknown')
        print(f"✅ {name}: {version}")
        return True
    except ImportError:
        print(f"❌ {name}: Chưa cài")
        return False

print("=" * 60)
print("KIỂM TRA MÔI TRƯỜNG FLAPPY HERO")
print("=" * 60)

packages = [
    ("Python", None),
    ("Pygame", "pygame"),
    ("MediaPipe", "mediapipe"),
    ("OpenCV", "cv2"),
    ("NumPy", "numpy"),
    ("SQLite3", "sqlite3"),
]

print(f"\nPython: {sys.version}")
print()

missing = []
for name, import_name in packages:
    if import_name is None:
        continue
    if not check_package(name, import_name):
        missing.append(name)

print("\n" + "=" * 60)

if not missing:
    print("✅ TẤT CẢ CÁC PACKAGE ĐÃ CÀI ĐẠT!")
    print("=" * 60)
    
    # Test camera
    print("\n🎥 Kiểm tra Camera...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                h, w = frame.shape[:2]
                print(f"✅ Camera sẵn có: {w}x{h}")
            else:
                print("⚠️  Camera không thể chụp ảnh")
            cap.release()
        else:
            print("❌ Không thể mở camera")
    except Exception as e:
        print(f"❌ Lỗi camera: {e}")
    
    # Test MediaPipe
    print("\n🤖 Kiểm tra MediaPipe Hand Detection...")
    try:
        import mediapipe as mp
        mp_hands = mp.solutions.hands
        hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.6
        )
        print("✅ MediaPipe Hand Detection sẵn có")
        hands.close()
    except Exception as e:
        print(f"❌ Lỗi MediaPipe: {e}")
    
    # Test Database
    print("\n💾 Kiểm tra Database...")
    try:
        import sqlite3
        from database import DatabaseManager
        db = DatabaseManager(":memory:")
        db.create_table()
        db.add_score("Test", 100)
        scores = db.get_top_scores(1)
        if scores and scores[0][1] == 100:
            print("✅ Database hoạt động tốt")
        else:
            print("⚠️  Database có vấn đề")
    except Exception as e:
        print(f"❌ Lỗi Database: {e}")
    
    print("\n" + "=" * 60)
    print("🎮 SẴN SÀNG CHƠI GAME!")
    print("=" * 60)
    print("\nChạy: python main.py")
    
else:
    print(f"❌ CÒN THIẾU {len(missing)} PACKAGE:")
    print("=" * 60)
    for pkg in missing:
        print(f"  - {pkg}")
    
    print("\n📦 Cài đặt lệnh:")
    print("  pip install pygame mediapipe==0.10.9 opencv-python numpy")
    
    sys.exit(1)
