# 🚀 Hướng Dẫn Nhanh - Hệ Thống 3 Màn Chơi

## 🎮 Màn Hình Chính

Khi khởi động game, bạn sẽ thấy:
```
┌─────────────────────────┐
│    FLAPPY HERO MAX      │
│                         │
│  [BẮT ĐẦU]  [HƯỚNG DẪN] │
│             [CÀI ĐẶT]   │
└─────────────────────────┘
```

## 🎯 Bước 1: Nhấn [BẮT ĐẦU]

Sau khi nhấn **BẮT ĐẦU**, bạn sẽ được chuyển đến...

## 🎯 Bước 2: CHỌN ĐỘ KHÓ ⭐

### 3 Lựa Chọn:

```
┌────────────────────────────────────────┐
│           CHỌN ĐỘ KHÓ                  │
│                                        │
│ ⭐ BÌNH THƯỜNG - Ống thường             │
│ (Gap rộng, tốc độ chậm, ammo nhiều)   │
│                                        │
│ ⭐⭐ KHÓ - Ống hẹp & nhanh              │
│ (Gap hẹp, tốc độ nhanh, ammo trung bìn │
│                                        │
│ ⭐⭐⭐ CỰC KHÓ - Thách thức cực đại     │
│ (Gap siêu hẹp, siêu nhanh, ammo hiếm) │
│                                        │
│              [QUAY LẠI]                │
└────────────────────────────────────────┘
```

## ✅ Bước 3: Chọn Mode & Chơi

### Chọn Mode Nao?

**🟢 BÌNH THƯỜNG (Normal)** - Cho người mới:
- Khoảng cách ống: **178px** (Rộng)
- Tốc độ: **3.0** (Chậm vừa phải)
- Ammo xuất hiện: **82%** (Hay thấy)
- Độ khó: ⭐ Dễ

**🟠 KHÓ (Hard)** - Cho người chơi thường:
- Khoảng cách ống: **140px** (Hẹp)
- Tốc độ: **4.0** (Nhanh)
- Ammo xuất hiện: **55%** (Trung bình)
- Độ khó: ⭐⭐ Khó

**🔴 CỰC KHÓ (Expert)** - Cho hardcore gamers:
- Khoảng cách ống: **100px** (Siêu hẹp)
- Tốc độ: **5.0** (Siêu nhanh)
- Ammo xuất hiện: **30%** (Hiếm)
- Độ khó: ⭐⭐⭐ Cực khó

## 🎮 Cách Chơi

### Điều Khiển:
- **SPACE** hoặc **CLICK**: Bay lên
- **P**: Tạm dừng
- **F11**: Toàn màn hình
- **ESC**: Thoát khỏi mode select

### Mục Tiêu:
1. **Tránh ống xanh** - Chạm vào = Game Over
2. **Lấy viên đạn vàng** - +1-5 điểm tùy combo
3. **Tích tũy combo** - Đạt dài nhất có thể

### Điểm Tính:
- **+1 điểm**: Vượt qua 1 ống
- **+Combo Points**: Lấy viên đạn (combo càng dài = điểm càng cao)

## 📊 Quy Luật Độ Khó

Khi bạn chơi, độ khó **tự động tăng** mỗi khi đạt 10 điểm:

```
Score: 0-9   → Difficulty 1 (Gap 178px)
Score: 10-19 → Difficulty 2 (Gap 170px)
Score: 20-29 → Difficulty 3 (Gap 162px)
Score: 30+   → Các mức cao hơn (gap giảm + tốc độ tăng)
```

**Mỗi mode có tốc độ giảm gap khác nhau:**
- **Normal**: Giảm 8px/level (dễ tích ứng)
- **Hard**: Giảm 10px/level (khó hơn)
- **Expert**: Giảm 8px/level nhưng bắt đầu từ 100px (siêu khó từ đầu)

## 🌓 Hiệu Ứng Day/Night

Cứ mỗi 3 điểm, trời sẽ chuyển đổi:
- **Trời SÁNG**: Xanh đẹp
- **Trời TỐI**: Tối tưng tăm (khó nhìn = khó hơn)

Trạng thái hiển thị ở **góc phải trên**

## 🎵 Âm Thanh

Game có âm thanh cho:
- 🎵 Nhạc nền (chơi suốt)
- 📢 Hiệu ứng khi bay (flap)
- 💰 Âm thanh lấy tiền (coin)
- ✅ Âm thanh vượt ống (pipe_pass)
- 💥 Âm thanh thua (game_over)

**Bật/Tắt âm thanh:** Vào [CÀI ĐẶT] từ menu chính

## 💾 Lưu Game

Điểm số của bạn được **tự động lưu** vào cơ sở dữ liệu:
- Cao nhất của mỗi session
- Tổng điểm của session hiện tại
- Tất cả các mode chia sẻ chung leaderboard

(Trong tương lai có thể chia riêng per-mode)

## 🏆 Chiến Lược Chơi

### Để Chơi Mode BÌNH THƯỜNG:
1. Tập trung vào **timing** - khi nào để bay
2. **Lấy tất cả ammo** - chúng rất nhiều
3. Xây dựng **combo dài** để điểm cao
4. Làm quen với trọng lực

### Để Chơi Mode KHÓ:
1. **Tính toán chính xác** - không có lỗi lớn
2. **Chọn ammo thông minh** - không thể lấy tất cả
3. Dự báo tốc độ tăng
4. Kiểm soát tâm lý (căng thẳng hơn)

### Để Chơi Mode CỰC KHÓ:
1. **Perfect execution** - 1 sai = thua
2. **Rhythm play** - tìm node flap hoàn hảo
3. **Ammo selectivity cực cao** - chỉ lấy khi an toàn 100%
4. **Mental toughness** - rất khó, cần kiên nhẫn

## 🎯 Bài Tập Hệ Mục Tiêu

Thử đạt các mục tiêu sau để phát triển kỹ năng:

### Giai Đoạn 1: Làm quen (Mode BÌNH THƯỜNG)
- [ ] Đạt 20 điểm mà không thua
- [ ] Xây dựng combo 5
- [ ] Lấy 10 viên ammo
- [ ] Chơi đến tối/sáng 10 lần

### Giai Đoạn 2: Cải thiện (Mode KHÓ)
- [ ] Đạt 10 điểm
- [ ] Đạt 30 điểm
- [ ] Lấy ammo mà không chạm ống
- [ ] Combo 3

### Giai Đoạn 3: Chinh phục (Mode CỰC KHÓ)
- [ ] Đạt 5 điểm
- [ ] Lấy 1 viên ammo an toàn
- [ ] Đạt 10 điểm (= MASTER!)

## ⚙️ Cài Đặt

Nhấn [CÀI ĐẶT] từ menu chính để:
- **Bật/Tắt âm thanh** - Toggle button
- **Điều chỉnh âm lượng** - Slider 0-100%

Thiết lập được **lưu tự động**

## 🆘 Cần Trợ Giúp?

### Nếu game chậm:
- Tắt các chương trình khác
- Cố gắng chơi ở độ phân giải thấp

### Nếu âm thanh không nghe thấy:
- Kiểm tra âm lượng hệ thống
- Vào [CÀI ĐẶT] để bật âm thanh
- Kiểm tra tệp audio trong `assets/sounds/`

### Nếu điểm số không lưu:
- Kiểm tra quyền truy cập thư mục `db/`
- Xóa file `game_database.db` để reset

## 🚀 Sẵn Sàng?

```
1. Khởi động: python main.py
2. Chọn: [BẮT ĐẦU]
3. Chọn Mode ⭐ / ⭐⭐ / ⭐⭐⭐
4. Chơi & Vui Vẻ! 🎮
```

**Chúc bạn chơi vui! Đạt kỷ lục cao nhất! 🏆**

---

Để chi tiết hơn, xem `GAME_MODES.md` hoặc `CHANGELOG.md`

