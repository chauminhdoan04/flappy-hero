# Flappy Hero MAX - Game Modes Documentation

## 🎮 Hệ Thống Độ Khó - 3 Màn Chơi

Trò chơi Flappy Hero MAX hiện tại hỗ trợ **3 màn chơi** với độ khó tăng dần. Mỗi màn chơi có thiết kế riêng biệt về bố cục, chướng ngại vật và mục tiêu.

---

## 📊 Chi Tiết Các Mode

### 🟢 Mode 1: BÌNH THƯỜNG (Normal)
**⭐ Đối tượng:** Người chơi mới bắt đầu

| Thông số | Giá trị |
|----------|--------|
| **Gap Height (Khoảng cách ống)** | 178px |
| **Base Pipe Speed** | 3.0 px/frame |
| **Ammo Spawn Rate** | 82% (cao) |
| **Difficulty Scaling** | `gap_h = max(110, 178 - (challenge-1)*8)` |
| **Speed Scaling** | `speed = 3.0 + min(2.2, score*0.03)` |
| **Max Gap Width** | 178px → 110px (tối thiểu) |

**Đặc điểm:**
- Khoảng cách ống rộng, dễ bay qua
- Tốc độ tăng từ từ
- Ammo xuất hiện thường xuyên
- Phù hợp để làm quen với cơ chế
- Combo dễ kiếm

**Mục tiêu:** Đạt score cao nhất có thể, học cơ bản

---

### 🟠 Mode 2: KHÓ (Hard)
**⭐⭐ Đối tượng:** Người chơi có kinh nghiệm

| Thông số | Giá trị |
|----------|--------|
| **Gap Height** | 140px (hẹp hơn) |
| **Base Pipe Speed** | 4.0 px/frame (+1.0) |
| **Ammo Spawn Rate** | 55% (thấp hơn) |
| **Difficulty Scaling** | `gap_h = max(100, 140 - (challenge-1)*10)` |
| **Speed Scaling** | `speed = 4.0 + min(2.5, score*0.04)` |
| **Max Gap Width** | 140px → 100px |

**Đặc điểm:**
- Khoảng cách ống hẹp hơn, cần kỹ năng cao hơn
- Tốc độ ống nhanh hơn từ đầu
- Ammo xuất hiện ít hơn, phải chọn lựa
- Gap giảm nhanh hơn khi score tăng
- Yêu cầu timing chính xác

**Mục tiêu:** Thách thức bản thân, cải thiện kỹ năng

---

### 🔴 Mode 3: CỰC KHÓ (Expert)
**⭐⭐⭐ Đối tượng:** Người chơi chuyên nghiệp

| Thông số | Giá trị |
|----------|--------|
| **Gap Height** | 100px (rất hẹp) |
| **Base Pipe Speed** | 5.0 px/frame (+2.0) |
| **Ammo Spawn Rate** | 30% (hiếm nhất) |
| **Difficulty Scaling** | `gap_h = max(80, 100 - (challenge-1)*8)` |
| **Speed Scaling** | `speed = 5.0 + min(3.0, score*0.05)` |
| **Max Gap Width** | 100px → 80px |

**Đặc điểm:**
- Khoảng cách ống rất hẹp, chỉ có 1-2 pixel margin
- Tốc độ ống siêu nhanh từ lúc bắt đầu
- Ammo hiếm hoi, cần chiến lược để tích tũy
- Phải tập trung cao độ 100%
- Combo rất khó kiếm
- Tốc độ tăng theo score rất nhanh

**Mục tiêu:** Chinh phục thử thách tối đa, đạt kỷ lục cao nhất

---

## 📈 So Sánh Biểu Đồ

```
Difficulty Curve by Mode:
┌─────────────────────┐
│ Gap Height (px)     │
│ 200┤◎               │
│ 180┤●               │
│ 160┤│             ◎ │
│ 140┤│●         ◎   │
│ 120┤││     ◎       │
│ 100┤││ ◎           │
│  80┤│││┴◎          │
│  60└──────────────┘ │
    0  10 20 30 Score │
    
  ● Normal | ◎ Hard | ◎ Expert
```

---

## 🎯 Chiến Lược Chơi Từng Mode

### Chiến lược Mode BÌNH THƯỜNG:
1. Học hồi phục cơ bản (timing flap)
2. Quen với tốc độ tăng dần
3. Thu thập ammo để tích điểm bonus
4. Luyện tập phối hợp khoảng cách và tốc độ

### Chiến lược Mode KHÓ:
1. Chứng minh bạn làm chủ được kỹ năng cơ bản
2. Phải có khoảng cách tính toán chính xác
3. Chọn lựa ammo strategically (không thể thu tất cả)
4. Dự báo tốc độ tăng và chuẩn bị tâm lý

### Chiến lược Mode CỰC KHÓ:
1. **Tập trung tuyệt đối:** 1 sai lầm = Game Over
2. **Rhythm play:** Tối ưu hóa flap rhythm cho tốc độ cố định
3. **Ammo selectivity:** Chỉ lấy ammo khi nó không đe dọa tính mạng
4. **Peak performance:** Cần phát huy tối đa khả năng

---

## 🔧 Chi Tiết Cơ Chế Khó

### Tính Toán Challenge:
```python
challenge = max(1, score // 10 + 1)
# Score 0-9:   challenge = 1
# Score 10-19: challenge = 2
# Score 20-29: challenge = 3
# ...
```

### Giảm Gap dựa trên Mode:
**Normal Mode:**
- Giảm 8px mỗi challenge
- Gap min: 110px (độ an toàn: 67px từ giữa)

**Hard Mode:**
- Giảm 10px mỗi challenge (nhanh hơn)
- Gap min: 100px (độ an toàn: 50px)

**Expert Mode:**
- Giảm 8px mỗi challenge
- Gap min: 80px (độ an toàn: 40px, RẤT NHỎ)

### Tốc độ Pipe:
**Normal:** `3.0 + min(2.2, score*0.03)` → max 5.2 px/frame
**Hard:**   `4.0 + min(2.5, score*0.04)` → max 6.5 px/frame  
**Expert:** `5.0 + min(3.0, score*0.05)` → max 8.0 px/frame

---

## 🏆 Hệ Thống Điểm (Unified)

Tất cả mode sử dụng hệ thống điểm **giống nhau**:
- **+1 điểm:** Vượt qua 1 ống
- **+challenge × (1 + combo//3) điểm:** Lấy 1 ammo

### Ví dụ:
- **Normal Mode**, score 20, combo 3: +2 × (1 + 1) = +4 điểm
- **Hard Mode**, score 20, combo 3: +2 × (1 + 1) = +4 điểm (lực cạnh tranh cao)
- **Expert Mode**, score 20, combo 3: +2 × (1 + 1) = +4 điểm (nhưng khó đạt)

---

## 🎬 Flow Máy Chơi

```
┌─────────────────┐
│  Intro Screen   │
│ (Main Menu)     │
└────────┬────────┘
         │ [Start]
         ▼
┌─────────────────┐
│  Mode Selection │ ◄─── MỚI!
│  - Normal       │
│  - Hard         │
│  - Expert       │
└────────┬────────┘
         │ [Chọn Mode]
         ▼
┌──────────────────┐
│ Play Round       │
│ (Gameplay)       │
│ Mode-specific    │
└────────┬─────────┘
         │ [Game Over]
         ▼
┌──────────────────┐
│ Game Over Screen │
│ [Replay/Menu]    │
└────────┬─────────┘
         │
    ┌────┴─────┐
    │           │
  [Replay]   [Menu]
    │           │
    └─────┬─────┘
          │ Quay về Mode Select
          ▼
    (Loop tiếp)
```

---

## 📝 Ghi Chú

- **Database:** Tất cả mode chia sẻ 1 bảng score, không phân biệt mode
- **Sound:** Âm thanh như nhau cho tất cả mode
- **Gravity:** Trọng lực cách không đổi (dễ transfer skills giữa mode)
- **Visual:** Nền trời (day/night) hoạt động như nhau, cycle mỗi 3 điểm

---

## 🚀 Cải Tiến Trong Tương Lai

Có thể mở rộng thêm với:
- **Mode 4: Multiplayer Race** - Chơi cùng bạn bè
- **Mode 5: Time Attack** - Chơi trong thời gian giới hạn
- **Mode 6: Obstacle Mode** - Chướng ngại vật di động
- **Mode 7: Endless** - Không có giới hạn score
- **Leaderboard** - So sánh điểm từng mode riêng biệt

---

## 👾 Testing

Để test từng mode:
1. Chọn mode trong **Menu Chọn Độ Khó**
2. Chơi đủ lâu để nhìn thấy difficulty escalation
3. Kiểm tra ammo spawn rate
4. So sánh tốc độ giữa các mode

**Pro Tip:** Luyện tập Normal trước, sau đó thử Hard, cuối cùng Expert để trở thành master! 🎮

