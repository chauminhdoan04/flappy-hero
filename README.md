# 🎮 Flappy Hero MAX - Game Update v2.0

## 📋 Mô Tả

**Flappy Hero MAX** là phiên bản nâng cấp của Flappy Bird với **3 màn chơi khác nhau** và độ khó tăng dần. Trò chơi được viết bằng **Python + Pygame** với hệ thống âm thanh hoàn chỉnh, quản lý cơ sở dữ liệu, và hỗ trợ điều khiển bằng cử chỉ tay.

### 🎯 Tính Năng Chính (v2.0)

✨ **3 Màn Chơi (Modes):**
- ⭐ **BÌNH THƯỜNG** - Dành cho người mới (Gap 178px, Speed 3.0)
- ⭐⭐ **KHÓ** - Để chơi thường (Gap 140px, Speed 4.0, Ammo 55%)
- ⭐⭐⭐ **CỰC KHÓ** - Cho hardcore (Gap 100px, Speed 5.0, Ammo 30%)

🎵 **Hệ Thống Âm Thanh:**
- Nhạc nền liên tục
- Hiệu ứng âm thanh khi: bay, lấy coin, vượt ống, thua game
- Settings screen để bật/tắt âm thanh và điều chỉnh âm lượng

🎮 **Gameplay:**
- Vật lý chuyển động dựa trên trọng lực
- Thu thập ammo (tiền vàng) để tăng điểm
- Hệ thống combo - lấy ammo liên tiếp để nhân điểm
- Day/night cycling - trời thay đổi mỗi 3 điểm
- Escalating difficulty - gap giảm, tốc độ tăng theo score

👋 **Điều Khiển:**
- SPACE / Click để bay
- P để tạm dừng
- F11 để fullscreen
- Hand gesture support (camera-based)

💾 **Persistent Data:**
- SQLite database cho điểm số
- Sound settings lưu trữ (on/off, volume)
- Leaderboard theo session

---

## 📁 Cấu Trúc File

```
project_08_flappy_hero/
│
├── 📄 main.py                    # Game chính (~920 lines)
│                                 # - Classes: Bird, Pipe, Cloud, Star, AmmoItem
│                                 # - Functions: 5 screen functions + game loop
│                                 # - NEW: mode_select_screen(), play_round(mode)
│
├── 📄 database.py                # Quản lý SQLite database
│                                 # - DatabaseManager class
│                                 # - Tables: scores, settings
│                                 # - Methods: save/get scores, sound settings
│
├── 📄 sound_manager.py           # Quản lý âm thanh
│                                 # - SoundManager class
│                                 # - 7 audio files: flap, coin, pipe_pass, etc.
│                                 # - Graceful fallback nếu audio missing
│
├── 📄 hand_control.py            # Điều khiển bằng cử chỉ tay
│                                 # - OpenCV-based hand tracking
│                                 # - Returns hand position for flap trigger
│
├── 📄 vn_font.py                 # Font tiếng Việt support
│
├── 📄 generate_sounds.py          # Script tạo audio files
│                                 # - Generates 7 WAV files
│                                 # - Run để tạo/regenerate sounds
│
├── 📂 assets/
│   └── 📂 sounds/                 # Audio files
│       ├── flap.wav
│       ├── coin.wav
│       ├── pipe_pass.wav
│       ├── game_over.wav
│       ├── background.wav
│       ├── win.wav
│       └── button_click.wav
│
├── 📂 db/
│   └── 📄 game_database.db       # SQLite database (auto-create)
│
├── 📚 Documentation:
│   ├── README.md                 # File này
│   ├── QUICKSTART.md             # Hướng dẫn nhanh chơi game
│   ├── GAME_MODES.md             # Chi tiết 3 mode, chiến lược
│   ├── CHANGELOG.md              # Lịch sử thay đổi v1.0 → v2.0
│   └── DATA_FLOW_DETAILED.md     # Architecture (old)
│
└── 🧪 Testing:
    ├── test_hand.py              # Test hand gesture detection
    ├── check_env.py              # Environment check
    └── test_structure.py          # NEW - Structure verification
```

---

## 🚀 Cách Chạy

### Yêu Cầu Hệ Thống

```
- Python 3.8+
- pygame >= 2.0
- numpy
- opencv-python (nếu dùng hand gesture)
- pillow
```

### Cài Đặt

```bash
# Clone/Download project
cd project_08_flappy_hero

# Cài packages
pip install pygame numpy opencv-python pillow

# (Optional) Tạo virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### Chạy Game

```bash
python main.py
```

### Chạy Script Kiểm Tra

```bash
# Verify structure & imports
python test_structure.py

# Generate audio files (nếu missing)
python generate_sounds.py
```

---

## 🎮 Hướng Dẫn Chơi

### Game Flow
```
Start → [BẮT ĐẦU] → Mode Select → Gameplay → Game Over → [Replay/Menu]
           ↓                                                    ↓
        [HƯỚNG DẪN] → Guide Screen                        Quay về Mode Select
           ↓
        [CÀI ĐẶT] → Sound Settings
```

### Chọn Mode

Sau nhấn [BẮT ĐẦU], bạn sẽ chọn:

| Mode | Gap | Speed | Ammo | Khó |
|------|-----|-------|------|-----|
| ⭐ Normal | 178px | 3.0 | 82% | ⭐ |
| ⭐⭐ Hard | 140px | 4.0 | 55% | ⭐⭐ |
| ⭐⭐⭐ Expert | 100px | 5.0 | 30% | ⭐⭐⭐ |

### Gameplay

**Mục tiêu:**
1. Tránh ống xanh (Pipe)
2. Lấy viên đạn vàng (Ammo)
3. Xây dựng combo để tăng điểm

**Điều khiển:**
- SPACE / Click: Bay lên
- P: Tạm dừng
- F11: Fullscreen
- ESC: Thoát mode select

**Scoring:**
- +1 điểm: Vượt qua 1 ống
- +Combo Points: Lấy ammo (combo càng dài = điểm càng cao)

### Difficulty Scaling

Mỗi 10 điểm, độ khó tăng:
- Gap giảm (ống hẹp hơn)
- Tốc độ tăng (ống di chuyển nhanh hơn)
- Ammo spawn rate giảm (ammo ít hơn trên Hard/Expert)

---

## 📊 Game Constants

Các hằng số chính (trong `main.py`):

```python
# Canvas size
W, H = 480, 640

# Difficulty defaults
BASE_GAP_H = 178        # Normal mode gap width
MIN_GAP_H = 110         # Minimum gap (Normal)
BASE_PIPE_SPEED = 3.0   # Normal mode speed

# Physics
GRAVITY = 0.4
FLAP_STRENGTH = -8.0
MAX_FALL_SPEED = 8.0

# Colors
SKY_TOP = (110, 175, 245)
PIPE_C = (60, 160, 60)
```

---

## 🔧 Kiến Trúc Code

### Main Classes

**Bird** - Player character
- Position, velocity, rotation
- Flap mechanic (SPACE)
- Collision detection
- Drawing dengan rotation effect

**Pipe** - Obstacles
- Variable gap height per pipe
- Scrolling mechanism
- Collision detection (gap vs bird)

**AmmoItem** - Collectibles
- Pulsing animation (sine wave)
- Collision detection
- Scoring

**Cloud, Star** - Background
- Parallax scrolling
- Day/night alpha blending
- Twinkling effects

### Main Functions

**intro_screen()** → "start", "guide", "settings", "exit"
- Menu chính với nút BẮT ĐẦU, HƯỚNG DẪN, CÀI ĐẶT

**mode_select_screen()** → "normal", "hard", "expert", "back", "exit"  
- NEW: Chọn độ khó
- Hiển thị 3 nút mode với mô tả

**guide_screen()** → "back", "exit"
- Hướng dẫn chơi game

**settings_screen()** → "back", "exit"
- Bật/tắt âm thanh
- Điều chỉnh âm lượng (0-100%)

**play_round(best_score, mode)** → (score, quit, ammo, best_score)
- Main game loop
- Mode-specific difficulty scaling
- Collision detection, ammo spawning, combo tracking
- Day/night cycling

**game_over_screen()** → "replay", "exit"
- Hiển thị điểm, best score, session total
- Replay hoặc quit

**run_game()**
- Orchestrates all screens
- Game flow controller

---

## 📈 Difficulty System

### Normal Mode
```
Score: 0-9   → Gap 178px, Speed 3.0
Score: 10-19 → Gap 170px, Speed 3.3
Score: 20-29 → Gap 162px, Speed 3.6
...
Min Gap: 110px, Max Speed: ~5.2
```

### Hard Mode
```
Score: 0-9   → Gap 140px, Speed 4.0
Score: 10-19 → Gap 130px, Speed 4.4
Score: 20-29 → Gap 120px, Speed 4.8
...
Min Gap: 100px, Max Speed: ~6.5
```

### Expert Mode
```
Score: 0-9   → Gap 100px, Speed 5.0
Score: 10-19 → Gap 92px, Speed 5.5
Score: 20-29 → Gap 84px, Speed 6.0
...
Min Gap: 80px, Max Speed: ~8.0
```

---

## 💾 Database Schema

### Table: scores
```sql
CREATE TABLE scores (
    id INTEGER PRIMARY KEY,
    name TEXT,
    score INTEGER,
    timestamp DATETIME
);
```

### Table: settings
```sql
CREATE TABLE settings (
    key TEXT PRIMARY KEY,
    value TEXT
);
```

**Keys in settings:**
- `sound_enabled`: "true" / "false"
- `sound_volume`: "0" to "100"

---

## 🎵 Audio Files

7 WAV files được tạo / required:

| File | Tác Dụng | Thời Lượng |
|------|----------|-----------|
| flap.wav | Khi bird bay lên | ~200ms |
| coin.wav | Khi lấy ammo | ~300ms |
| pipe_pass.wav | Vượt qua ống | ~150ms |
| game_over.wav | Khi thua | ~500ms |
| win.wav | Khi thắng (future) | ~500ms |
| background.wav | Nhạc nền loop | ~30s |
| button_click.wav | Khi click button | ~100ms |

**Generation:**
```bash
python generate_sounds.py  # Tạo all 7 files
```

---

## 🐛 Known Issues & Workarounds

### Issue: Âm thanh không nghe thấy
**Solution:**
1. Kiểm tra âm lượng hệ thống
2. Vào Settings, bật Sound
3. Run `generate_sounds.py` để tạo audio files

### Issue: Game chậm
**Solution:**
1. Tắt các ứng dụng khác
2. Thử chạy fullscreen (F11)
3. Cập nhật graphics drivers

### Issue: Hand gesture không hoạt động
**Solution:**
1. Cài OpenCV: `pip install opencv-python`
2. Kiểm tra webcam hoạt động
3. Test với `python test_hand.py`

---

## 🎓 Learning Resources

### Nếu Muốn Mở Rộng:

1. **Thêm Mode mới:**
   - Thêm case trong `play_round(mode)`
   - Điều chỉnh gap_h, pipe_speed, ammo_spawn_rate

2. **Thêm Obstacle Types:**
   - Tạo class mới (e.g., MovingPipe, RotatingPipe)
   - Add collision detection

3. **Thêm Power-ups:**
   - Tạo class PowerUp
   - Add scoring logic
   - Add visual effect

4. **Leaderboard:**
   - Query `scores` table
   - Sort by score DESC
   - Display top 10

5. **Multiplayer:**
   - Split screen mode
   - Network play (socket/networking)

---

## 📝 File Descriptions

- **main.py**: Core game (920 lines)
- **database.py**: Persistent storage
- **sound_manager.py**: Audio management
- **hand_control.py**: Hand gesture input
- **generate_sounds.py**: Audio generation utility
- **GAME_MODES.md**: Detailed mode documentation
- **QUICKSTART.md**: Quick start guide
- **CHANGELOG.md**: Version history
- **test_structure.py**: Verification script

---

## 🔗 Dependencies

```
pygame>=2.0          - Game engine
numpy                - Numerical
pillow               - Image processing
opencv-python       - Hand detection (optional)
```

---

## 📞 Support

### Troubleshooting Checklist:

- [ ] Python 3.8+ installed
- [ ] pygame installed: `pip list | grep pygame`
- [ ] Sound files exist: `ls assets/sounds/`
- [ ] Database accessible: `db/game_database.db`
- [ ] Syntax valid: `python -m py_compile main.py`
- [ ] Run structure test: `python test_structure.py`

---

## 🎉 Conclusion

**Flappy Hero MAX v2.0** thêm 3 màn chơi với độ khó tăng dần, mỗi màn có thiết kế riêng biệt. Tất cả được tích hợp với hệ thống âm thanh hoàn chỉnh, quản lý cơ sở dữ liệu, và hỗ trợ nhiều cách chơi.

**Enjoy the game!** 🎮🎵

---

```
         _____
        /     \
       | () () |
       |   >   |
        \ --- /
          |||
         /|||
        #####

    Flappy Hero MAX
        v2.0 Ready!
```

