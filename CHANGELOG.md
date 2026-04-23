# 🎮 Flappy Hero MAX - Update Log

## Version 2.0 - Multi-Level System ✨

### ✅ Những Thay Đổi Chính

#### 1. **Hệ Thống 3 Màn Chơi Mới** 
   - **Mode Bình Thường (Normal)**: Gap 178px, tốc độ 3.0 - Dành cho người mới
   - **Mode Khó (Hard)**: Gap 140px, tốc độ 4.0 - Dành cho chuyên gia
   - **Mode Cực Khó (Expert)**: Gap 100px, tốc độ 5.0 - Thách thức tối đa

#### 2. **Màn Hình Chọn Mode Mới**
   ```
   CHỌN ĐỘ KHÓ
   ⭐ BÌNH THƯỜNG - Ống thường
   ⭐⭐ KHÓ - Ống hẹp & nhanh
   ⭐⭐⭐ CỰC KHÓ - Thách thức cực đại
   [QUAY LẠI]
   ```

#### 3. **Độ Khó Tăng Dần (Progressive Difficulty)**
   Mỗi mode có:
   - **Khoảng cách ống (Gap Height)** giảm dần
   - **Tốc độ ống (Pipe Speed)** tăng dần
   - **Tỷ lệ spawn ammo** thay đổi

| Mode | Gap Start | Gap Min | Speed Start | Speed Max |
|------|-----------|---------|-------------|-----------|
| Normal | 178px | 110px | 3.0 | ~5.2 |
| Hard | 140px | 100px | 4.0 | ~6.5 |
| Expert | 100px | 80px | 5.0 | ~8.0 |

#### 4. **Cơ Chế Ammo Khác Nhau**
   - **Normal**: 82% spawn rate (dễ lấy)
   - **Hard**: 55% spawn rate (trung bình)
   - **Expert**: 30% spawn rate (hiếm, require strategy)

### 📝 Sửa Đổi Code

#### File: `main.py`

**Thêm hàng số màu mới:**
```python
ORANGE = (255, 165, 70)
ORANGE_HOVER = (275, 185, 90)
RED_HOVER = (250, 70, 70)
```

**Hàm mới: `mode_select_screen()`** (dòng ~565)
- Hiển thị 3 nút mode với màu sắc khác nhau
- Trả về mode string: "normal", "hard", "expert", "back", "exit"
- Hỗ trợ keyboard (Escape), mouse click, window events

**Sửa đổi: `play_round(best_score, mode="normal")`** (dòng ~720)
- Nhận tham số `mode` để điều chỉnh gameplay
- Mode-specific gap_h ban đầu
- Mode-specific pipe_speed ban đầu
- Mode-specific ammo_spawn_rate

**Sửa đổi: Tính toán Difficulty**
```python
if mode == "normal":
    gap_h = max(MIN_GAP_H, BASE_GAP_H - (challenge - 1) * 8)
    pipe_speed = BASE_PIPE_SPEED + min(2.2, score * 0.03)
elif mode == "hard":
    gap_h = max(100, 140 - (challenge - 1) * 10)
    pipe_speed = BASE_PIPE_SPEED + 1.0 + min(2.5, score * 0.04)
else:  # expert
    gap_h = max(80, 100 - (challenge - 1) * 8)
    pipe_speed = BASE_PIPE_SPEED + 2.0 + min(3.0, score * 0.05)
```

**Sửa đổi: Display Mode Name**
- Hiển thị biểu tượng mode trên góc phải màn hình
- Example: "⭐⭐ KHÓ  Trời: SÁNG"

**Sửa đổi: `run_game()`** (Flow chính)
```python
# Thêm bước chọn mode trước khi chơi
mode = mode_select_screen()
if mode == "exit": return
if mode == "back": continue

score, user_quit, ammo_count, best_score = play_round(best_score, mode)
```

### 🎮 User Experience

**Flow Trò Chơi:**
```
Menu Principal 
    ↓
[Bắt Đầu]
    ↓
Chọn Độ Khó (Regular/Hard/Expert)
    ↓
Chơi Game (Mode-specific)
    ↓
Game Over Screen
    ↓
[Chơi Lại] → Quay về "Chọn Độ Khó"
[Menu]    → Quay về "Menu Principal"
```

**Ưu Điểm:**
✅ Người chơi mới có Mode dễ để bắt đầu  
✅ Người chơi có kinh nghiệm có thể chọn Hard  
✅ Hardcore players có Expert để thử thách  
✅ Skill transfer giữa các mode (cùng physics)  
✅ Sound/Database/UI giống nhau cho tất cả mode  

### 🔍 Testing Checklist

- [ ] Chọn Mode Normal → Chơi được không lag
- [ ] Chọn Mode Hard → Gap hẹp hơn, tốc độ nhanh hơn
- [ ] Chọn Mode Expert → Gap cực hẹp, tốc độ rất nhanh
- [ ] Ammo spawn rate khác nhau trên từng mode
- [ ] Difficulty scaling hoạt động chính xác
- [ ] Sound effects chơi bình thường trên tất cả mode
- [ ] Score persist đúng trên cơ sở dữ liệu
- [ ] Chơi lại chọn mode khác có thể được
- [ ] ESC/Back nút hoạt động từ Mode Select

### 📊 Phương Pháp Đánh Giá Điểm

Tất cả mode sử dụng **cùng hệ thống điểm**:
- **+1 điểm**: Vượt qua 1 ống
- **+challenge × (1 + combo//3)**: Lấy 1 ammo

Điều này có nghĩa:
- Score không bị "giảm khó" trên các mode cao hơn
- Expert mode scores tự nhiên sẽ thấp hơn vì harder
- Leaderboard có thể chia riêng per-mode sau

### 📚 Documentation

Xem `GAME_MODES.md` để:
- Chi tiết từng mode
- Chiến lược chơi
- Biểu đồ so sánh
- Flow máy chơi
- Ghi chú kỹ thuật

### 🚀 Kế Hoạch Tương Lai

Có thể cải tiến sau:
- [ ] Leaderboard riêng per-mode
- [ ] Unlock modes (unlock Hard khi Normal score > 50, etc.)
- [ ] Custom mode builder
- [ ] Time-based challenges
- [ ] Obstacle variety per-mode

---

## Version History

### v2.0 (Hiện tại)
✨ Thêm hệ thống 3 -level mode
🎯 Mode selection screen
📈 Progressive difficulty
🔧 Fine-tuned ammo mechanics

### v1.1
✅ Hệ thống âm thanh hoàn chỉnh
🎵 Background music + sound effects
⚙️ Settings screen with volume control
💾 Database cho sound preferences

### v1.0
🎮 Flappy Hero game cơ bản
🚀 Physics engine đơn giản
💰 Ammo collection system
🌓 Day/night cycling

---

## 🎓 Hướng Dẫn Chơi

### Für Beginners (Mode Normal):
1. Nhấn **SPACE** hoặc **Click** để bay
2. Tránh ống xanh
3. Lấy viên đạn vàng để tăng điểm
4. Cố gắng đạt streak dài (combo)

### Für Experts (Mode Hard/Expert):
1. Require chính xác cao
2. Phải dự báo tốc độ
3. Lựa chọn ammo strategically
4. Maintain focus cao

### Settings (Cài đặt):
- **Âm thanh**: Bật/Tắt
- **Volume**: Điều chỉnh 0-100%

---

Made with ❤️ using Pygame

