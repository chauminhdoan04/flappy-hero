# 🎵 Hệ Thống Âm Thanh - Flappy Hero MAX

## Tổng Quan
Hệ thống âm thanh toàn diện đã được thêm vào game Flappy Hero MAX, bao gồm:
- 🎶 Nhạc nền
- 🔊 Hiệu ứng âm thanh cho các sự kiện trong game
- 🎚️ Điều chỉnh âm lượng
- 🔇 Bật/tắt âm thanh

## Các File Đã Thêm/Sửa Đổi

### 1. **sound_manager.py** (File Mới)
Quản lý toàn bộ hệ thống âm thanh của game.

**Các Phương Thức Chính:**
- `SoundManager(enabled=True, volume=0.7)` - Khởi tạo
- `play_sound(sound_name)` - Phát âm thanh bất kỳ
- `set_volume(volume)` - Đặt mức âm lượng (0.0 - 1.0)
- `set_enabled(enabled)` - Bật/tắt âm thanh
- `play_button_click()` - Phát âm thanh nút
- `play_flap()` - Phát âm thanh bay
- `play_coin()` - Phát âm thanh ăn đạn
- `play_pipe_pass()` - Phát âm thanh vượt ống
- `play_game_over()` - Phát âm thanh game over
- `play_background_music()` - Phát nhạc nền
- `stop_all()` - Dừng tất cả âm thanh

### 2. **database.py** (Sửa Đổi)
Thêm hai bảng settings để lưu cài đặt âm thanh:
- `sound_enabled` - Trạng thái bật/tắt âm thanh
- `sound_volume` - Mức âm lượng

**Các Phương Thức Mới:**
```python
db.get_sound_enabled()      # Lấy trạng thái
db.set_sound_enabled(bool)  # Đặt trạng thái
db.get_sound_volume()       # Lấy mức âm lượng
db.set_sound_volume(float)  # Đặt mức âm lượng
```

### 3. **main.py** (Sửa Đổi)
Tích hợp hệ thống âm thanh vào game:
- Khởi tạo `SoundManager` từ cài đặt cơ sở dữ liệu
- **Thêm nút "CÀI ĐẶT"** vào menu chính
- Tạo **màn hình cài đặt âm thanh** mới
- Phát âm thanh khi:
  - ✈️ Bay (SPACE)
  - 📍 Vượt qua ống
  - 💛 Ăn đạn/ammo
  - 💥 Chết/Thua
  - 🖱️ Nhấn nút
- Phát **nhạc nền** khi chơi

### 4. **generate_sounds.py** (File Mới)
Script tạo các file âm thanh WAV. Chạy một lần:
```bash
python generate_sounds.py
```

## Các File Âm Thanh

```
assets/sounds/
├── button_click.wav     # Bleep ngắn cho nút
├── flap.wav            # Âm thanh khi bay
├── coin.wav            # Âm thanh ăn đạn
├── pipe_pass.wav       # Âm thanh vượt ống
├── game_over.wav       # Âm thanh thua (buồn)
├── win.wav             # Âm thanh thắng (vui)
└── background.wav      # Nhạc nền
```

## 🎮 Cách Sử Dụng

### 1. Mở Cài Đặt
Từ menu chính, nhấn nút **"CÀI ĐẶT"**

### 2. Bật/Tắt Âm Thanh
Nhấn nút **"✓ BẬT ÂM THANH"** hoặc **"✗ TẮT ÂM THANH"**

### 3. Điều Chỉnh Âm Lượng
- Nhấn **"-"** để giảm âm lượng
- Nhấn **"+"** để tăng âm lượng
- Hiển thị phần trăm: **0% - 100%**
- Thanh trượt trực quan

### 4. Lưu Cài Đặt
Tất cả cài đặt được **lưu tự động** vào database

## 🔧 Thông Tin Kỹ Thuật

### Định Dạng Âm Thanh
- **Format:** WAV (Waveform Audio File Format)
- **Mỗi tệp:** Mono, 16-bit, 22050Hz
- **Kích thước:** Nhỏ (~50KB mỗi file)

### Âm Thanh Được Phát Lúc
| Sự Kiện | Âm Thanh |
|---------|---------|
| Nhấn nút menu | `button_click.wav` |
| Nhấn SPACE để bay | `flap.wav` |
| Ăn đạn/ammo | `coin.wav` |
| Vượt qua ống | `pipe_pass.wav` |
| Va chạm/Chết | `game_over.wav` |
| Nhạc nền (lặp) | `background.wav` |

### Đặc Điểm Thiết Kế

1. **Graceful Fallback**
   - Nếu file âm thanh không tìm thấy, game vẫn chơi bình thường
   - Không có lỗi, chỉ có cảnh báo

2. **Hiệu Năng**
   - Sử dụng 4 channels cho sound effects
   - Nhạc nền phát trên channel riêng
   - Không ảnh hưởng đến FPS

3. **Tương Thích**
   - Hoạt động trên Windows, macOS, Linux
   - Pygame mixer xử lý phần cứng âm thanh

## 📝 Ví Dụ Sử Dụng

### Khởi Tạo Sound Manager
```python
from sound_manager import SoundManager
import pygame

pygame.init()
sound_manager = SoundManager(enabled=True, volume=0.7)
```

### Phát Âm Thanh
```python
sound_manager.play_button_click()
sound_manager.play_flap()
sound_manager.play_coin()
sound_manager.play_pipe_pass()
sound_manager.play_game_over()
```

### Điều Chỉnh Âm Lượng
```python
sound_manager.set_volume(0.5)  # 50%
volume = sound_manager.get_volume()  # Lấy mức hiện tại
```

### Bật/Tắt
```python
sound_manager.set_enabled(False)  # Tắt
sound_manager.set_enabled(True)   # Bật
is_on = sound_manager.is_enabled()  # Kiểm tra
```

## 🐛 Khắc Phục Sự Cố

### Không nghe thấy âm thanh
1. Kiểm tra cài đặt âm thanh trong game
2. Kiểm tra âm lượng hệ thống máy tính
3. Xác nhận các file trong `assets/sounds/`
4. Kiểm tra plugin pygame mixer

### Lỗi khi chạy
1. Đảm bảo `pygame` đã cài đặt: `pip install pygame`
2. Chạy `python generate_sounds.py` để tạo file âm thanh

## 📊 Cấu Trúc Cơ Sở Dữ Liệu

```sql
CREATE TABLE settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
)

-- Giá trị mặc định
INSERT INTO settings VALUES
  ('sound_enabled', '1')      -- 1 = bật, 0 = tắt
  ('sound_volume', '0.7')     -- 0.0 - 1.0
```

## 🎯 Các Tính Năng Tương Lai

- [ ] Âm thanh explosion khi chia tách combo
- [ ] Âm thanh level up khi tăng ải
- [ ] Danh sách phát nhạc nền
- [ ] Cài đặt âm thanh cho từng loại hiệu ứng
- [ ] Hỗ trợ nhạc nền từ file người dùng

---

**Tạo ngày:** 15/4/2026  
**Phiên bản:** 1.0  
**Trạng thái:** ✅ Hoàn Thành
