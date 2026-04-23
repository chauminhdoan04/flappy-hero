# -*- coding: utf-8 -*-
import sys
import random
import pygame
from database import DatabaseManager
from hand_control import create_hand_controller
from sound_manager import SoundManager

pygame.init()

# =========================
# WINDOW + LOGICAL CANVAS
# =========================
W, H = 480, 640
window_w, window_h = W, H
is_fullscreen = False

window = pygame.display.set_mode((window_w, window_h), pygame.RESIZABLE)
screen = pygame.Surface((W, H))
pygame.display.set_caption("Flappy Hero MAX")
clock = pygame.time.Clock()
FPS = 60

# =========================
# COLORS
# =========================
SKY_TOP = (110, 175, 245)
SKY_BOT = (180, 225, 255)
NIGHT_TOP = (15, 25, 55)
NIGHT_BOT = (45, 65, 110)

GROUND = (100, 180, 60)
GROUND_DARK = (70, 145, 45)
PIPE_C = (60, 160, 60)
PIPE_HL = (95, 200, 95)

WHITE = (255, 255, 255)
RED = (230, 50, 50)
DARK = (35, 45, 70)
BLACK = (0, 0, 0)

BLUE_BTN = (46, 134, 222)
BLUE_BTN_HOVER = (65, 154, 242)
GREEN_BTN = (46, 184, 117)
GREEN_BTN_HOVER = (66, 204, 137)
GRAY_BTN = (120, 130, 150)
GRAY_BTN_HOVER = (140, 150, 170)
ORANGE = (255, 165, 70)

# Plane colors
PLANE_BODY = (245, 180, 35)
PLANE_WING = (220, 150, 25)
PLANE_GLASS = (180, 230, 255)
PLANE_NOSE = (230, 90, 70)

# Ammo colors
AMMO_COLOR = (255, 215, 0)
AMMO_INNER = (255, 245, 180)
AMMO_TIP = (210, 160, 40)

# Obstacle colors
OBSTACLE_STATIC_COLOR = (180, 100, 50)
OBSTACLE_STATIC_LIGHT = (255, 150, 80)
OBSTACLE_SPIKE_COLOR = (220, 50, 50)
OBSTACLE_SPIKE_LIGHT = (255, 100, 100)
OBSTACLE_MOVING_COLOR = (50, 150, 200)
OBSTACLE_MOVING_LIGHT = (100, 200, 255)

# =========================
# GAME CONSTANTS
# =========================
GROUND_Y = H - 60
PIPE_W = 70
BASE_GAP_H = 178
MIN_GAP_H = 110
BASE_PIPE_SPEED = 3.0
MAX_WRONG_ANSWERS = 3  # Sai 3 lần -> game over

# =========================
# QUIZ QUESTIONS
# =========================
QUIZ_QUESTIONS = [
    {
        "question": "Thủ đô của Việt Nam là gì?",
        "options": ["Hà Nội", "Hồ Chí Minh", "Đà Nẵng", "Huế"],
        "correct": 0
    },
    {
        "question": "2 + 3 = ?",
        "options": ["4", "5", "6", "7"],
        "correct": 1
    },
    {
        "question": "Bạn có đẹp không?",
        "options": ["Có", "Không", "Chưa biết", "Không quan trọng"],
        "correct": 0
    },
    {
        "question": "Năm nào Việt Nam độc lập?",
        "options": ["1945", "1954", "1975", "1986"],
        "correct": 0
    },
    {
        "question": "Có bao nhiêu phút trong một giờ?",
        "options": ["30 phút", "45 phút", "60 phút", "90 phút"],
        "correct": 2
    },
    {
        "question": "Tài sản của bạn nếu thắng ở câu hỏi này là?",
        "options": ["10 điểm", "20 điểm", "30 điểm", "40 điểm"],
        "correct": 1
    },
]

font_xl = pygame.font.SysFont("tahoma", 58, bold=True)
font_lg = pygame.font.SysFont("tahoma", 42, bold=True)
font_md = pygame.font.SysFont("tahoma", 30, bold=True)
font_sm = pygame.font.SysFont("tahoma", 22)
font_xs = pygame.font.SysFont("tahoma", 18, bold=True)

# =========================
# DATA + HAND CONTROL + SOUND SYSTEM
# =========================
db = DatabaseManager("flappy_hero.db")
db.create_table()

sound_enabled = db.get_sound_enabled()
sound_volume = db.get_sound_volume()
sound_manager = SoundManager(enabled=sound_enabled, volume=sound_volume)
sound_manager.play_background_music()

hand_controller = create_hand_controller()
USE_HAND_GESTURE = hand_controller is not None

# Lấy tên người chơi từ database
current_player_name = db.get_player_name()


# =========================
# UTILS
# =========================
def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


def lerp(a, b, t):
    return a + (b - a) * t


def blend_color(c1, c2, t):
    return (
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
    )


# =========================
# WINDOW SCALE + VIEWPORT
# =========================
def get_viewport():
    scale = min(window_w / W, window_h / H)
    vw = max(1, int(W * scale))
    vh = max(1, int(H * scale))
    ox = (window_w - vw) // 2
    oy = (window_h - vh) // 2
    return ox, oy, vw, vh


def present():
    ox, oy, vw, vh = get_viewport()
    window.fill(BLACK)
    scaled = pygame.transform.smoothscale(screen, (vw, vh))
    window.blit(scaled, (ox, oy))
    pygame.display.flip()


def get_game_mouse_pos():
    mx, my = pygame.mouse.get_pos()
    ox, oy, vw, vh = get_viewport()
    if mx < ox or my < oy or mx > ox + vw or my > oy + vh:
        return -9999, -9999
    gx = int((mx - ox) * W / vw)
    gy = int((my - oy) * H / vh)
    return gx, gy


def handle_window_event(event):
    global window, window_w, window_h, is_fullscreen

    if event.type == pygame.VIDEORESIZE and not is_fullscreen:
        window_w = max(360, event.w)
        window_h = max(480, event.h)
        window = pygame.display.set_mode((window_w, window_h), pygame.RESIZABLE)

    if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
        is_fullscreen = not is_fullscreen
        if is_fullscreen:
            info = pygame.display.Info()
            window_w, window_h = info.current_w, info.current_h
            window = pygame.display.set_mode((window_w, window_h), pygame.FULLSCREEN)
        else:
            window_w, window_h = W, H
            window = pygame.display.set_mode((window_w, window_h), pygame.RESIZABLE)


# =========================
# BACKGROUND OBJECTS    
# =========================
class Cloud:
    def __init__(self):
        self.x = random.uniform(0, W)
        self.y = random.uniform(50, GROUND_Y - 180)
        self.speed = random.uniform(0.15, 0.45)
        self.size = random.randint(22, 42)

    def update(self):
        self.x -= self.speed
        if self.x < -80:
            self.x = W + random.randint(10, 80)
            self.y = random.uniform(50, GROUND_Y - 180)

    def draw(self):
        s = self.size
        col = (255, 255, 255, 90)
        surf = pygame.Surface((s * 3, s * 2), pygame.SRCALPHA)
        pygame.draw.circle(surf, col, (s, s), s // 2 + 6)
        pygame.draw.circle(surf, col, (s + 20, s - 4), s // 2 + 10)
        pygame.draw.circle(surf, col, (s + 40, s), s // 2 + 4)
        screen.blit(surf, (int(self.x), int(self.y)))


class Star:
    def __init__(self):
        self.x = random.randint(0, W - 1)
        self.y = random.randint(8, GROUND_Y - 100)
        self.twinkle = random.uniform(0.0, 1.0)

    def draw(self, night_alpha):
        if night_alpha <= 0.02:
            return
        pulse = (pygame.time.get_ticks() * 0.003 + self.twinkle * 6.28)
        a = int((110 + 100 * (0.5 + 0.5 * __import__("math").sin(pulse))) * night_alpha)
        if a < 8:
            return
        surf = pygame.Surface((3, 3), pygame.SRCALPHA)
        surf.fill((255, 255, 255, a))
        screen.blit(surf, (self.x, self.y))


# =========================
# ENTITIES
# =========================
class Bird:
    def __init__(self):
        self.x = 110
        self.y = float(H // 2)
        self.vy = 0.0
        self.alive = True

    def flap(self):
        self.vy = -6.2
        sound_manager.play_flap()

    def update(self):
        if not USE_HAND_GESTURE:
            self.vy += 0.35
            self.y += self.vy

        if self.y < 30:
            self.y = 30
            self.vy = 0

        if self.y > GROUND_Y - 18:
            self.y = GROUND_Y - 18
            self.alive = False

    @property
    def rect(self):
        return pygame.Rect(self.x - 22, int(self.y) - 14, 44, 28)

    def draw(self):
        x = int(self.x)
        y = int(self.y)

        # nghiêng theo vận tốc
        tilt = clamp(self.vy * 2.3, -18, 22)

        # vẽ lên surface riêng rồi rotate
        plane = pygame.Surface((54, 42), pygame.SRCALPHA)

        body_points = [(6, 24), (14, 12), (32, 12), (45, 21), (32, 30), (14, 30)]
        wing_points = [(22, 21), (10, 34), (35, 27)]
        tail_points = [(10, 19), (4, 6), (18, 14)]

        pygame.draw.polygon(plane, PLANE_BODY, body_points)
        pygame.draw.polygon(plane, PLANE_WING, wing_points)
        pygame.draw.polygon(plane, PLANE_WING, tail_points)
        pygame.draw.ellipse(plane, PLANE_GLASS, (28, 14, 10, 7))
        pygame.draw.circle(plane, PLANE_NOSE, (45, 21), 3)

        rotated = pygame.transform.rotate(plane, -tilt)
        r = rotated.get_rect(center=(x, y))
        screen.blit(rotated, r.topleft)


class Pipe:
    def __init__(self, x, gap_h):
        self.x = float(x)
        self.gap_h = gap_h
        self.gap_y = random.randint(140, GROUND_Y - 140)
        self.passed = False

    def update(self, speed):
        self.x -= speed

    def reset(self, x, gap_h):
        self.x = float(x)
        self.gap_h = gap_h
        self.gap_y = random.randint(130, GROUND_Y - 130)
        self.passed = False

    def get_rects(self):
        top_h = self.gap_y - self.gap_h // 2
        bot_y = self.gap_y + self.gap_h // 2
        top = pygame.Rect(int(self.x), 0, PIPE_W, top_h)
        bot = pygame.Rect(int(self.x), bot_y, PIPE_W, H)
        return top, bot

    def draw(self):
        top, bot = self.get_rects()
        pygame.draw.rect(screen, PIPE_C, top, border_radius=8)
        pygame.draw.rect(screen, PIPE_C, bot, border_radius=8)
        # viền sáng
        pygame.draw.rect(screen, PIPE_HL, (top.x + 8, top.y, 6, top.height), border_radius=4)
        pygame.draw.rect(screen, PIPE_HL, (bot.x + 8, bot.y, 6, bot.height), border_radius=4)


class AmmoItem:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.r = 10
        self.phase = random.uniform(0, 6.28)

    @property
    def rect(self):
        return pygame.Rect(int(self.x - self.r), int(self.y - self.r), self.r * 2, self.r * 2)

    def update(self, speed):
        self.x -= speed

    def draw(self):
        t = pygame.time.get_ticks() * 0.008 + self.phase
        pulse = 1.0 + 0.08 * __import__("math").sin(t)
        rr = max(8, int(self.r * pulse))

        pygame.draw.circle(screen, AMMO_COLOR, (int(self.x), int(self.y)), rr)
        pygame.draw.circle(screen, AMMO_INNER, (int(self.x), int(self.y)), rr - 4)
        pygame.draw.rect(screen, AMMO_TIP, (int(self.x - 3), int(self.y - rr - 6), 6, 8), border_radius=2)


class ObstacleStatic:
    """Chướng ngại vật tĩnh (hộp vuông hoặc spike)."""
    def __init__(self, x, y, width=40, height=40, obstacle_type="box"):
        self.x = float(x)
        self.y = float(y)
        self.width = width
        self.height = height
        self.obstacle_type = obstacle_type  # "box" hoặc "spike"
        self.time_alive = 0

    @property
    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    def update(self, speed):
        self.x -= speed
        self.time_alive += 1

    def draw(self):
        rect = self.rect
        
        if self.obstacle_type == "box":
            # Hộp chướng ngại vật
            pygame.draw.rect(screen, (180, 100, 50), rect, border_radius=5)
            pygame.draw.rect(screen, (255, 150, 80), (rect.x + 3, rect.y + 3, rect.width - 6, rect.height - 6), border_radius=4)
        
        elif self.obstacle_type == "spike":
            # Spike (gai)
            points = [
                (rect.centerx, rect.top),
                (rect.right, rect.bottom),
                (rect.centerx, rect.bottom - 8),
                (rect.left, rect.bottom)
            ]
            pygame.draw.polygon(screen, (220, 50, 50), points)
            pygame.draw.polygon(screen, (255, 100, 100), [(p[0], p[1]-1) for p in points], 2)


class ObstacleMoving:
    """Chướng ngại vật di chuyển (di chuyển lên/xuống hoặc xung quanh)."""
    def __init__(self, x, y, width=35, height=50, move_type="vertical"):
        self.x = float(x)
        self.y = float(y)
        self.start_y = float(y)
        self.width = width
        self.height = height
        self.move_type = move_type  # "vertical" hoặc "bounce"
        self.move_amplitude = 60  # Khoảng cách di chuyển
        self.move_speed = 2.0  # Tốc độ di chuyển
        self.time_offset = 0

    @property
    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    def update(self, speed):
        self.x -= speed
        self.time_offset += 1
        
        if self.move_type == "vertical":
            # Di chuyển lên/xuống theo sine wave
            t = self.time_offset * self.move_speed * 0.03
            offset = self.move_amplitude * __import__("math").sin(t)
            self.y = self.start_y + offset
        
        elif self.move_type == "bounce":
            # Bounce lên xuống
            t = self.time_offset * self.move_speed * 0.03
            offset = abs(self.move_amplitude * __import__("math").sin(t))
            self.y = self.start_y - offset

    def draw(self):
        rect = self.rect
        
        # Vẽ chướng ngại vật di chuyển (mầu xanh lam)
        pygame.draw.rect(screen, (50, 150, 200), rect, border_radius=6)
        pygame.draw.rect(screen, (100, 200, 255), (rect.x + 2, rect.y + 2, rect.width - 4, rect.height - 4), border_radius=5)
        
        # Vẽ mũi tên chỉ hướng di chuyển
        mid_x = rect.centerx
        mid_y = rect.centery
        pygame.draw.line(screen, (255, 255, 255), (mid_x, mid_y - 5), (mid_x, mid_y + 5), 3)
        pygame.draw.line(screen, (255, 255, 255), (mid_x - 5, mid_y), (mid_x + 5, mid_y), 3)


class QuizQuestion:
    """Quản lý câu hỏi trắc nghiệm."""
    def __init__(self):
        # Chọn ngẫu nhiên câu hỏi
        self.current_q = random.choice(QUIZ_QUESTIONS)
        self.question = self.current_q["question"]
        self.options = self.current_q["options"]
        self.correct_idx = self.current_q["correct"]
        self.answered = False
        self.selected_idx = -1
    
    def get_answer_rects(self):
        """Trả về danh sách Rect cho 4 đáp án."""
        rects = []
        start_y = 280
        for i in range(len(self.options)):
            y = start_y + i * 70
            rect = pygame.Rect(W // 2 - 130, y, 260, 50)
            rects.append(rect)
        return rects
    
    def check_answer(self, option_idx):
        """Kiểm tra câu trả lời. Trả về True nếu đúng."""
        self.selected_idx = option_idx
        self.answered = True
        return option_idx == self.correct_idx


# =========================
# DRAWING
# =========================
def draw_gradient_background(night_alpha, clouds, stars, ground_scroll):
    top = blend_color(SKY_TOP, NIGHT_TOP, night_alpha)
    bot = blend_color(SKY_BOT, NIGHT_BOT, night_alpha)

    for y in range(H):
        t = y / H
        col = blend_color(top, bot, t)
        pygame.draw.line(screen, col, (0, y), (W, y))

    for s in stars:
        s.draw(night_alpha)
    for c in clouds:
        c.draw()

    # Đất + sức chuyển động
    pygame.draw.rect(screen, GROUND, (0, GROUND_Y, W, H - GROUND_Y))
    stripe_w = 28
    x0 = -int(ground_scroll) % stripe_w
    for x in range(x0 - stripe_w, W + stripe_w, stripe_w):
        pygame.draw.rect(screen, GROUND_DARK, (x, GROUND_Y + 34, stripe_w // 2, 10))


def draw_button(rect, text, base_color, hover_color, icon_text=None, font_size="md"):
    """
    Vẽ một nút.
    font_size: "xl", "lg", "md" (mặc định), "sm", "xs"
    """
    mouse_pos = get_game_mouse_pos()
    hovered = rect.collidepoint(mouse_pos)

    shadow = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    shadow.fill((0, 0, 0, 95))
    screen.blit(shadow, (rect.x, rect.y + 3))

    pygame.draw.rect(screen, hover_color if hovered else base_color, rect, border_radius=14)

    # Chọn font dựa trên tham số
    fonts = {
        "xl": font_xl,
        "lg": font_lg,
        "md": font_md,
        "sm": font_sm,
        "xs": font_xs
    }
    selected_font = fonts.get(font_size, font_md)
    
    label = selected_font.render(text, True, WHITE)
    label_rect = label.get_rect(center=rect.center)
    
    # Nếu text quá rộng, cắt nó
    if label_rect.width > rect.width - 20:
        label = selected_font.render(text, True, WHITE)
        label_rect = label.get_rect(center=rect.center)
    
    screen.blit(label, label_rect)

    if icon_text:
        icon_center = (rect.right - 22, rect.centery)
        pygame.draw.circle(screen, WHITE, icon_center, 10)
        icon = font_xs.render(icon_text, True, base_color if not hovered else hover_color)
        screen.blit(icon, icon.get_rect(center=icon_center))

    return hovered


def draw_score_panel(score, ammo_count, challenge, combo, best_score, wrong_answers=0):
    panel_w, panel_h = 232, 88
    panel_x, panel_y = W - panel_w - 10, 10
    panel = pygame.Rect(panel_x, panel_y, panel_w, panel_h)

    bg = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
    bg.fill((25, 35, 58, 180))
    screen.blit(bg, (panel_x, panel_y))
    pygame.draw.rect(screen, (255, 255, 255), panel, 1, border_radius=10)

    line1 = font_xs.render(f"Điểm:{score}  Đạn:{ammo_count}  Chí:{challenge}", True, WHITE)
    line2 = font_xs.render(f"Combo:{combo}  Best:{best_score}", True, ORANGE if combo >= 2 else WHITE)
    
    # Hiển thị bộ đếm sai
    strikes_color = WHITE
    if wrong_answers == 1:
        strikes_color = (255, 200, 0)  # Vàng
    elif wrong_answers == 2:
        strikes_color = (255, 100, 0)  # Cam
    elif wrong_answers >= 3:
        strikes_color = RED
    
    line3 = font_xs.render(f"Sai: {wrong_answers}/{MAX_WRONG_ANSWERS}", True, strikes_color)
    
    screen.blit(line1, (panel_x + 10, panel_y + 10))
    screen.blit(line2, (panel_x + 10, panel_y + 36))
    screen.blit(line3, (panel_x + 10, panel_y + 62))


def draw_hint_top_right(text):
    txt = font_xs.render(text, True, WHITE)
    screen.blit(txt, (W - txt.get_width() - 12, 84))


def draw_pause_overlay():
    ov = pygame.Surface((W, H), pygame.SRCALPHA)
    ov.fill((0, 0, 0, 120))
    screen.blit(ov, (0, 0))
    t = font_lg.render("TẠM DỪNG", True, WHITE)
    h = font_sm.render("Nhấn P để tiếp tục", True, WHITE)
    screen.blit(t, t.get_rect(center=(W // 2, H // 2 - 20)))
    screen.blit(h, h.get_rect(center=(W // 2, H // 2 + 24)))

def draw_volume_bar(x, y, width, height, volume):
    """Draw a volume visualization bar"""
    pygame.draw.rect(screen, DARK, (x, y, width, height), border_radius=4)
    pygame.draw.rect(screen, WHITE, (x, y, width, height), 1, border_radius=4)
    fill_width = int(width * volume)
    if fill_width > 0:
        pygame.draw.rect(screen, BLUE_BTN, (x, y, fill_width, height), border_radius=4)

# =========================
# SCORE DB HELPERS
# =========================
def get_all_time_total():
    for fn_name in ("get_total_score", "get_total", "sum_scores", "get_sum_score"):
        if hasattr(db, fn_name):
            try:
                val = getattr(db, fn_name)()
                return int(val) if val is not None else 0
            except Exception:
                pass

    if hasattr(db, "get_scores"):
        try:
            data = db.get_scores()
            total = 0
            for item in data:
                if isinstance(item, (tuple, list)) and item:
                    total += int(item[-1])
                else:
                    total += int(item)
            return total
        except Exception:
            pass
    return 0


def save_score_to_db(score, player_name="Player"):
    """Lưu điểm vào database với tên người chơi."""
    # Sử dụng add_score nếu tồn tại (mới nhất)
    if hasattr(db, "add_score"):
        try:
            db.add_score(player_name, score)
            return
        except Exception:
            pass
    
    # Fallback cho các phiên bản cũ
    for fn_name in ("save_score", "insert_score"):
        if hasattr(db, fn_name):
            try:
                getattr(db, fn_name)(score)
                return
            except Exception:
                pass


# =========================
# SCREENS
# =========================
def intro_screen(session_total, best_score, player_name="Player"):
    start_btn = pygame.Rect(W // 2 - 110, 220, 220, 54)
    guide_btn = pygame.Rect(W // 2 - 110, 289, 220, 54)
    leaderboard_btn = pygame.Rect(W // 2 - 110, 358, 220, 54)
    edit_name_btn = pygame.Rect(W // 2 - 110, 427, 220, 54)
    exit_btn = pygame.Rect(W // 2 - 110, 496, 220, 54)

    clouds = [Cloud() for _ in range(6)]
    stars = [Star() for _ in range(44)]
    night_alpha = 0.0
    target = 0.0

    while True:
        clock.tick(FPS)
        clicked = False

        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True

        # intro Ä‘á»•i ngÃ y/Ä‘Ãªm cháº­m
        if pygame.time.get_ticks() % 7000 < 3500:
            target = 0.0
        else:
            target = 1.0
        night_alpha = lerp(night_alpha, target, 0.02)

        for c in clouds:
            c.update()

        draw_gradient_background(night_alpha, clouds, stars, ground_scroll=0)

        title = font_xl.render("FLAPPY HERO", True, WHITE)
        sub = font_sm.render("MAX UPGRADE", True, WHITE)
        screen.blit(title, title.get_rect(center=(W // 2, 55)))
        screen.blit(sub, sub.get_rect(center=(W // 2, 100)))

        all_total = get_all_time_total()
        t1 = font_sm.render(f"Tổng Điểm phiên: {session_total}", True, DARK)
        t2 = font_sm.render(f"Tích lũy: {all_total}   Best: {best_score}", True, DARK)
        screen.blit(t1, t1.get_rect(center=(W // 2, 130)))
        screen.blit(t2, t2.get_rect(center=(W // 2, 150)))
        
        # Hiển thị tên người chơi (GAP 25px từ stats)
        player_text = font_xs.render(f"Người chơi: {player_name}", True, ORANGE)
        screen.blit(player_text, player_text.get_rect(center=(W // 2, 175)))

        h_start = draw_button(start_btn, "Bắt ĐầU", BLUE_BTN, BLUE_BTN_HOVER)
        h_guide = draw_button(guide_btn, "HƯỚNG DẪN", GREEN_BTN, GREEN_BTN_HOVER, icon_text="?", font_size="sm")
        h_leaderboard = draw_button(leaderboard_btn, "BẢNG XẾP HẠNG", (100, 200, 255), (130, 220, 255), font_size="sm")
        h_edit = draw_button(edit_name_btn, "ĐỔI TÊN", ORANGE, (255, 185, 90))
        h_exit = draw_button(exit_btn, "THOÁT", GRAY_BTN, GRAY_BTN_HOVER)

        tip = font_xs.render("SPACE: bay | P: tạm dừng | F11: full màn hình", True, WHITE)
        screen.blit(tip, tip.get_rect(center=(W // 2, H - 36)))

        if clicked and h_start:
            sound_manager.play_button_click()
            return "start"
        if clicked and h_guide:
            sound_manager.play_button_click()
            return "guide"
        if clicked and h_leaderboard:
            sound_manager.play_button_click()
            return "leaderboard"
        if clicked and h_edit:
            sound_manager.play_button_click()
            return "edit_name"
        if clicked and h_exit:
            sound_manager.play_button_click()
            return "exit"

        present()


def player_name_screen():
    """Màn hình nhập tên người chơi."""
    player_name = db.get_player_name()
    if player_name == "Player":
        player_name = ""
    
    input_active = True
    cursor_blink = 0
    confirm_btn = pygame.Rect(W // 2 - 110, H // 2 + 120, 220, 54)
    
    while True:
        clock.tick(FPS)
        clicked = False
        cursor_blink += 1
        
        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit"
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and len(player_name.strip()) > 0:
                    # Lưu tên và quay lại
                    db.set_player_name(player_name.strip())
                    sound_manager.play_button_click()
                    return "confirmed"
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                    sound_manager.play_coin()
                elif event.key == pygame.K_ESCAPE:
                    # Quay lại menu nếu không nhập gì
                    return "cancel"
                elif len(player_name) < 20 and event.unicode.isprintable():
                    if ord(event.unicode) >= 32 and ord(event.unicode) <= 126:
                        player_name += event.unicode
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
        
        # Vẽ giao diện
        draw_gradient_background(0.0, [], [], 0)
        
        # Tiêu đề
        title = font_lg.render("NHẬP TÊN CỦA BẠN", True, WHITE)
        screen.blit(title, title.get_rect(center=(W // 2, 120)))
        
        # Hộp nhập tên
        input_box = pygame.Rect(W // 2 - 110, H // 2 - 40, 220, 50)
        pygame.draw.rect(screen, WHITE, input_box, 2, border_radius=10)
        
        # Vẽ text nhập
        display_text = player_name
        if cursor_blink % 60 < 30 and input_active:
            display_text += "|"
        
        name_surf = font_md.render(display_text, True, WHITE)
        name_rect = name_surf.get_rect(center=input_box.center)
        screen.blit(name_surf, name_rect)
        
        # Nút xác nhận
        mouse_pos = get_game_mouse_pos()
        btn_hovered = confirm_btn.collidepoint(mouse_pos)
        btn_color = BLUE_BTN_HOVER if btn_hovered else BLUE_BTN
        btn_text_color = WHITE
        
        if len(player_name.strip()) == 0:
            btn_color = GRAY_BTN
            btn_text_color = WHITE
        
        shadow = pygame.Surface((confirm_btn.width, confirm_btn.height), pygame.SRCALPHA)
        shadow.fill((0, 0, 0, 95))
        screen.blit(shadow, (confirm_btn.x, confirm_btn.y + 3))
        
        pygame.draw.rect(screen, btn_color, confirm_btn, border_radius=14)
        btn_label = font_md.render("XÁC NHẬN", True, btn_text_color)
        screen.blit(btn_label, btn_label.get_rect(center=confirm_btn.center))
        
        # Gợi ý
        hint = font_xs.render("Nhập tên (Max 20 ký tự) và nhấn ENTER", True, ORANGE)
        screen.blit(hint, hint.get_rect(center=(W // 2, H - 80)))
        
        # Xử lý click nút
        if clicked and btn_hovered and len(player_name.strip()) > 0:
            db.set_player_name(player_name.strip())
            sound_manager.play_button_click()
            return "confirmed"
        
        present()


def guide_screen():
    back_btn = pygame.Rect(W // 2 - 110, H - 98, 220, 54)

    while True:
        clock.tick(FPS)
        clicked = False

        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "back"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True

        # nền tính sáng
        draw_gradient_background(0.0, [], [], 0)

        title = font_lg.render("HƯỚNG DẪN CHÍNH", True, WHITE)
        screen.blit(title, title.get_rect(center=(W // 2, 100)))

        lines = [
            "1) Vượt qua ống: +1 điểm.",
            "2) Ăn đạn vàng: cộng điểm theo ải.",
            "3) Combo: Ăn liên tiếp trong ~2 giây.",
            "4) Mỗi 10 điểm tăng 1 ải (ống nhanh/hẹp hơn).",
            "5) Trời tự đổi sáng/tối mỗi 3 điểm.",
            "6) SPACE để bay (khi không dùng tay).",
            "7) P tạm dừng | F11 toàn màn hình.",
            "ESC hoặc QUAY LẠI để về menu."
        ]
        y = 160
        for line in lines:
            txt = font_sm.render(line, True, DARK)
            screen.blit(txt, txt.get_rect(center=(W // 2, y)))
            y += 36

        h_back = draw_button(back_btn, "QUAY LAI", GRAY_BTN, GRAY_BTN_HOVER)
        if clicked and h_back:
            sound_manager.play_button_click()
            return "back"

        present()


def settings_screen():
    back_btn = pygame.Rect(W // 2 - 110, H - 78, 220, 54)
    sound_toggle_btn = pygame.Rect(W // 2 - 180, H // 2 - 60, 100, 50)
    volume_up_btn = pygame.Rect(W // 2 - 20, H // 2 + 40, 40, 40)
    volume_down_btn = pygame.Rect(W // 2 + 40, H // 2 + 40, 40, 40)

    while True:
        clock.tick(FPS)
        clicked = False

        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "back"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True

        draw_gradient_background(0.0, [], [], 0)

        title = font_lg.render("CAI DAT", True, WHITE)
        screen.blit(title, title.get_rect(center=(W // 2, 80)))

        sound_text = "Am Thanh: " + ("BAT" if sound_manager.is_enabled() else "TAT")
        sound_label = font_md.render(sound_text, True, WHITE)
        screen.blit(sound_label, sound_label.get_rect(center=(W // 2, 180)))

        h_toggle = draw_button(sound_toggle_btn, "CAI", GREEN_BTN, GREEN_BTN_HOVER)
        if clicked and h_toggle:
            sound_manager.play_button_click()
            sound_manager.set_enabled(not sound_manager.is_enabled())
            db.set_sound_enabled(sound_manager.is_enabled())

        vol_label = font_md.render("Suc Manh:", True, WHITE)
        screen.blit(vol_label, (W // 2 - 230, H // 2 + 50))

        pygame.draw.rect(screen, DARK, (W // 2 - 100, H // 2 + 55, 160, 20), border_radius=4)
        pygame.draw.rect(screen, WHITE, (W // 2 - 100, H // 2 + 55, 160, 20), 1, border_radius=4)
        fill_width = int(160 * sound_manager.get_volume())
        if fill_width > 0:
            pygame.draw.rect(screen, BLUE_BTN, (W // 2 - 100, H // 2 + 55, fill_width, 20), border_radius=4)

        h_vol_up = draw_button(volume_up_btn, "+", BLUE_BTN, BLUE_BTN_HOVER)
        h_vol_down = draw_button(volume_down_btn, "-", BLUE_BTN, BLUE_BTN_HOVER)

        if clicked and h_vol_up:
            sound_manager.play_button_click()
            new_vol = min(1.0, sound_manager.get_volume() + 0.1)
            sound_manager.set_volume(new_vol)
            db.set_sound_volume(new_vol)

        if clicked and h_vol_down:
            sound_manager.play_button_click()
            new_vol = max(0.0, sound_manager.get_volume() - 0.1)
            sound_manager.set_volume(new_vol)
            db.set_sound_volume(new_vol)

        h_back = draw_button(back_btn, "QUAY LAI", GRAY_BTN, GRAY_BTN_HOVER)
        if clicked and h_back:
            sound_manager.play_button_click()
            return "back"

        present()


def leaderboard_screen():
    """Hiển thị bảng xếp hạng top 10 người chơi."""
    back_btn = pygame.Rect(W // 2 - 110, H - 80, 220, 54)
    
    while True:
        clock.tick(FPS)
        clicked = False
        
        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "back"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
        
        # Vẽ nền
        draw_gradient_background(0.0, [], [], 0)
        
        # Tiêu đề (sử dụng font md để vừa vặn)
        title = font_md.render("BẢNG XẾP HẠNG", True, WHITE)
        screen.blit(title, title.get_rect(center=(W // 2, 35)))
        
        # Lấy top 10 scores từ database
        top_scores = []
        if hasattr(db, "get_top_scores"):
            try:
                top_scores = db.get_top_scores(limit=10)
            except Exception:
                pass
        
        # Vẽ header cột
        header_color = ORANGE
        header_text = font_xs.render("STT    TÊN              ĐIỂM", True, header_color)
        screen.blit(header_text, (25, 90))
        pygame.draw.line(screen, header_color, (20, 110), (W - 20, 110), 2)
        
        # Vẽ danh sách
        y_pos = 128
        item_height = 32
        max_items = 8  # Hiển thị tối đa 8 người chơi
        
        if not top_scores:
            no_data = font_sm.render("Chưa có dữ liệu", True, DARK)
            screen.blit(no_data, no_data.get_rect(center=(W // 2, y_pos)))
        else:
            for idx, (name, score) in enumerate(top_scores[:max_items]):
                idx_num = idx + 1
                
                # Xác định màu dựa trên xếp hạng
                if idx_num == 1:
                    item_color = (255, 215, 0)  # Vàng (Top 1)
                elif idx_num == 2:
                    item_color = (192, 192, 192)  # Bạc (Top 2)
                elif idx_num == 3:
                    item_color = (205, 127, 50)  # Đồng (Top 3)
                else:
                    item_color = WHITE
                
                # Cắt tên nếu quá dài (max 10 ký tự)
                display_name = name[:10] if name else "Player"
                
                # Vẽ hàng xếp hạng với định dạng compact
                item_text = f"{idx_num:2d}.  {display_name:10s}  {score:5d}"
                item_surf = font_xs.render(item_text, True, item_color)
                screen.blit(item_surf, (30, y_pos))
                
                # Vẽ nền hình chữ nhật nhẹ cho mỗi hàng
                if idx % 2 == 0:
                    bg_rect = pygame.Rect(15, y_pos - 3, W - 30, item_height)
                    bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
                    bg_surf.fill((255, 255, 255, 10))
                    screen.blit(bg_surf, bg_rect.topleft)
                
                y_pos += item_height
        
        # Nút quay lại
        h_back = draw_button(back_btn, "QUAY LẠI", GRAY_BTN, GRAY_BTN_HOVER)
        if clicked and h_back:
            sound_manager.play_button_click()
            return "back"
        
        present()


def question_screen(quiz):
    """Hiển thị màn hình câu hỏi quiz."""
    answer_rects = quiz.get_answer_rects()
    
    while True:
        clock.tick(FPS)
        clicked = False
        
        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit", False  # (action, is_correct)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
        
        # Vẽ nền
        draw_gradient_background(0.0, [], [], 0)
        
        # Tiêu đề
        title = font_lg.render("TRẮC NGHIỆM", True, WHITE)
        screen.blit(title, title.get_rect(center=(W // 2, 50)))
        
        # Câu hỏi
        question_surf = font_sm.render(quiz.question, True, ORANGE)
        question_rect = question_surf.get_rect(center=(W // 2, 150))
        
        # Vẽ text câu hỏi (các dòng)
        words = quiz.question.split()
        lines = []
        current_line = []
        for word in words:
            current_line.append(word)
            test_text = " ".join(current_line)
            test_surf = font_sm.render(test_text, True, ORANGE)
            if test_surf.get_width() > W - 40:
                lines.append(" ".join(current_line[:-1]))
                current_line = [word]
        lines.append(" ".join(current_line))
        
        y = 140
        for line in lines:
            line_surf = font_sm.render(line, True, ORANGE)
            screen.blit(line_surf, line_surf.get_rect(center=(W // 2, y)))
            y += 30
        
        # Vẽ các đáp án
        mouse_pos = get_game_mouse_pos()
        for idx, rect in enumerate(answer_rects):
            # Xác định màu
            if quiz.answered:
                if idx == quiz.correct_idx:
                    btn_color = GREEN_BTN
                    btn_hover = GREEN_BTN_HOVER
                elif idx == quiz.selected_idx and idx != quiz.correct_idx:
                    btn_color = RED
                    btn_hover = RED
                else:
                    btn_color = GRAY_BTN
                    btn_hover = GRAY_BTN_HOVER
            else:
                hovered = rect.collidepoint(mouse_pos)
                btn_color = BLUE_BTN_HOVER if hovered else BLUE_BTN
                btn_hover = BLUE_BTN_HOVER
            
            # Vẽ nút
            shadow = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            shadow.fill((0, 0, 0, 95))
            screen.blit(shadow, (rect.x, rect.y + 3))
            pygame.draw.rect(screen, btn_color, rect, border_radius=14)
            
            # Vẽ text đáp án
            option_text = f"{chr(65+idx)}) {quiz.options[idx]}"
            option_surf = font_sm.render(option_text, True, WHITE)
            screen.blit(option_surf, option_surf.get_rect(center=rect.center))
            
            # Xử lý click
            if clicked and rect.collidepoint(mouse_pos) and not quiz.answered:
                is_correct = quiz.check_answer(idx)
                sound_manager.play_button_click()
                # Đợi 1 giây để người chơi thấy kết quả
                pygame.time.wait(1000)
                return "answer", is_correct
        
        present()


def play_round(best_score, player_name="Player"):
    bird = Bird()
    score = 0
    ammo_collected = 0
    wrong_answers = 0  # Bộ đếm lần sai

    combo = 0
    combo_timer = 0
    combo_window = FPS * 2

    night_alpha = 0.0
    ground_scroll = 0.0
    paused = False

    # nền
    clouds = [Cloud() for _ in range(7)]
    stars = [Star() for _ in range(56)]

    # difficulty dynamic
    challenge = 1
    gap_h = BASE_GAP_H
    pipe_speed = BASE_PIPE_SPEED

    pipes = [Pipe(W + i * (W // 3), gap_h) for i in range(3)]
    ammos = []
    obstacles = []  # Danh sách chướng ngại vật
    pipe_count = 0  # Đếm số ống để spawn chướng ngại vật ở ống thứ 3, 4

    # spawn ammo ban đầu
    for p in pipes:
        if random.random() < 0.75:
            yy = p.gap_y + random.randint(-p.gap_h // 3, p.gap_h // 3)
            yy = clamp(yy, 70, GROUND_Y - 70)
            ammos.append(AmmoItem(p.x + PIPE_W // 2, yy))

    while True:
        clock.tick(FPS)

        # -------- events --------
        for event in pygame.event.get():
            handle_window_event(event)

            if event.type == pygame.QUIT:
                return score, True, ammo_collected, best_score, wrong_answers

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = not paused
                if not USE_HAND_GESTURE and event.key == pygame.K_SPACE and not paused:
                    bird.flap()

        if paused:
            # draw paused frame
            draw_gradient_background(night_alpha, clouds, stars, ground_scroll)
            for p in pipes:
                p.draw()
            for a in ammos:
                a.draw()
            for obs in obstacles:
                obs.draw()
            bird.draw()
            draw_score_panel(score, ammo_collected, challenge, combo, best_score, wrong_answers)
            draw_hint_top_right("PAUSE")
            draw_pause_overlay()
            present()
            continue

        # -------- controls --------
        if USE_HAND_GESTURE:
            hand_y = 0.5
            try:
                _, _, _, hand_y = hand_controller.get_frame()
            except Exception:
                pass
            target_y = clamp(hand_y * H, 50, GROUND_Y - 50)
            bird.y = bird.y * 0.8 + target_y * 0.2
            bird.vy = 0

        # -------- update difficulty --------
        challenge = max(1, score // 10 + 1)
        gap_h = max(MIN_GAP_H, BASE_GAP_H - (challenge - 1) * 8)
        pipe_speed = BASE_PIPE_SPEED + min(2.2, score * 0.03)

        # trời sáng/tối theo mỗi 3 điểm (0-2 sáng, 3-5 tối, ...)
        target_night = 1.0 if ((score // 3) % 2 == 1) else 0.0
        night_alpha = lerp(night_alpha, target_night, 0.04)

        # combo timeout
        if combo_timer > 0:
            combo_timer -= 1
        else:
            combo = 0

        # bird physics
        bird.update()
        if not bird.alive:
            best_score = max(best_score, score)
            sound_manager.play_game_over()
            return score, False, ammo_collected, best_score, wrong_answers

        for c in clouds:
            c.update()

        ground_scroll += pipe_speed

        # pipes + collisions + pass
        for p in pipes:
            p.update(pipe_speed)

            if p.x + PIPE_W < 0:
                rightmost = max(pp.x for pp in pipes)
                p.reset(rightmost + W // 3, gap_h)
                pipe_count += 1

                # spawn ammo trong gap
                if random.random() < 0.82:
                    yy = p.gap_y + random.randint(-p.gap_h // 3, p.gap_h // 3)
                    yy = clamp(yy, 70, GROUND_Y - 70)
                    ammos.append(AmmoItem(p.x + PIPE_W // 2, yy))
                
                # spawn chướng ngại vật ở ống thứ 3 và 4 (pipe_count % 4 == 3 hoặc 0)
                if challenge >= 5 and (pipe_count % 4 == 3 or pipe_count % 4 == 0):
                    obs_type = random.choice(["static", "moving"])
                    
                    if obs_type == "static":
                        # Hộp hoặc spike
                        sub_type = random.choice(["box", "spike"])
                        obs_y = random.randint(100, GROUND_Y - 80)
                        obstacles.append(ObstacleStatic(p.x + PIPE_W + 20, obs_y, 40, 40, sub_type))
                    else:
                        # Di chuyển
                        move_type = random.choice(["vertical", "bounce"])
                        obs_y = random.randint(150, GROUND_Y - 100)
                        obstacles.append(ObstacleMoving(p.x + PIPE_W + 30, obs_y, 35, 50, move_type))

            top, bot = p.get_rects()
            if bird.rect.colliderect(top) or bird.rect.colliderect(bot):
                best_score = max(best_score, score)
                sound_manager.play_game_over()
                return score, False, ammo_collected, best_score, wrong_answers

            if not p.passed and p.x < bird.x:
                p.passed = True
                score += 1
                sound_manager.play_pipe_pass()

        # ammo update + collect
        for a in ammos[:]:
            a.update(pipe_speed)

            if a.x < -40:
                ammos.remove(a)
                continue

            if bird.rect.colliderect(a.rect):
                ammos.remove(a)
                ammo_collected += 1
                sound_manager.play_coin()

                # combo: Ăn liên tiếp trong 2s
                if combo_timer > 0:
                    combo += 1
                else:
                    combo = 1
                combo_timer = combo_window

                bonus = challenge + (combo // 3)
                score += bonus

        # obstacle update + collisions
        for obs in obstacles[:]:
            obs.update(pipe_speed)
            
            # Xoá obstacles ra khỏi màn hình
            if obs.x < -60:
                obstacles.remove(obs)
                continue
            
            # Va chạm với chướng ngại vật -> hiện câu hỏi
            if bird.rect.colliderect(obs.rect):
                question = QuizQuestion()
                action, is_correct = question_screen(question)
                
                if action == "exit":
                    best_score = max(best_score, score)
                    return score, True, ammo_collected, best_score, wrong_answers
                
                if not is_correct:
                    wrong_answers += 1
                    if wrong_answers >= MAX_WRONG_ANSWERS:
                        best_score = max(best_score, score)
                        sound_manager.play_game_over()
                        return score, False, ammo_collected, best_score, wrong_answers
                else:
                    # Trả lời đúng: cộng điểm thưởng
                    score += 10
                
                # Xoá obstacle và tiếp tục
                obstacles.remove(obs)
                continue

        best_score = max(best_score, score)

        # -------- draw --------
        draw_gradient_background(night_alpha, clouds, stars, ground_scroll)

        for p in pipes:
            p.draw()
        for a in ammos:
            a.draw()
        for obs in obstacles:
            obs.draw()
        bird.draw()

        draw_score_panel(score, ammo_collected, challenge, combo, best_score, wrong_answers)

        mode_txt = "Trời: TốI" if target_night > 0.5 else "Trời: SÁNG"
        draw_hint_top_right(mode_txt)

        if USE_HAND_GESTURE:
            try:
                cam = hand_controller.get_pygame_surface()
                if cam:
                    cam = pygame.transform.scale(cam, (118, 88))
                    pygame.draw.rect(screen, WHITE, (10, 10, 122, 92), 1, border_radius=8)
                    screen.blit(cam, (12, 12))
            except Exception:
                pass

        present()


def game_over_screen(score, session_total, best_score, wrong_answers=0):
    replay_btn = pygame.Rect(W // 2 - 115, H // 2 + 58, 230, 56)
    exit_btn = pygame.Rect(W // 2 - 115, H // 2 + 126, 230, 56)

    while True:
        clock.tick(FPS)
        clicked = False

        for event in pygame.event.get():
            handle_window_event(event)
            if event.type == pygame.QUIT:
                return "exit"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True

        draw_gradient_background(0.25, [], [], 0)

        panel = pygame.Rect(40, 145, W - 80, 310)
        bg = pygame.Surface((panel.width, panel.height), pygame.SRCALPHA)
        bg.fill((30, 40, 64, 210))
        screen.blit(bg, panel.topleft)
        pygame.draw.rect(screen, WHITE, panel, 1, border_radius=18)

        title = font_lg.render("GAME OVER", True, RED)
        s1 = font_sm.render(f"Điểm lần này: {score}", True, WHITE)
        s2 = font_sm.render(f"Tổng Điểm phiên: {session_total}", True, WHITE)
        s3 = font_sm.render(f"Tổng tích lũy: {get_all_time_total()}", True, WHITE)
        s4 = font_sm.render(f"Best hiện tại: {best_score}", True, ORANGE)
        
        # Hiển thị số lần sai
        strikes_color = WHITE if wrong_answers < MAX_WRONG_ANSWERS else RED
        s5 = font_sm.render(f"Lần sai: {wrong_answers}/{MAX_WRONG_ANSWERS}", True, strikes_color)

        screen.blit(title, title.get_rect(center=(W // 2, 190)))
        screen.blit(s1, s1.get_rect(center=(W // 2, 235)))
        screen.blit(s2, s2.get_rect(center=(W // 2, 260)))
        screen.blit(s3, s3.get_rect(center=(W // 2, 285)))
        screen.blit(s4, s4.get_rect(center=(W // 2, 310)))
        screen.blit(s5, s5.get_rect(center=(W // 2, 335)))

        h_replay = draw_button(replay_btn, "CHƠI LẠI", GREEN_BTN, GREEN_BTN_HOVER)
        h_exit = draw_button(exit_btn, "THOÁT", GRAY_BTN, GRAY_BTN_HOVER)

        if clicked and h_replay:
            sound_manager.play_button_click()
            return "replay"
        if clicked and h_exit:
            sound_manager.play_button_click()
            return "exit"

        present()


# =========================
# MAIN LOOP
# =========================
def run_game():
    global current_player_name
    session_total = 0
    best_score = 0

    while True:
        action = intro_screen(session_total, best_score, current_player_name)
        if action == "exit":
            return

        if action == "guide":
            g = guide_screen()
            if g == "exit":
                return
            continue
        
        if action == "leaderboard":
            result = leaderboard_screen()
            if result == "exit":
                return
            continue
        
        if action == "edit_name":
            result = player_name_screen()
            if result == "confirmed":
                current_player_name = db.get_player_name()
            elif result == "exit":
                return
            continue

        if action != "start":
            return

        score, user_quit, ammo_count, best_score, wrong_answers = play_round(best_score, current_player_name)
        if user_quit:
            return

        session_total += score
        save_score_to_db(score, current_player_name)

        action = game_over_screen(score, session_total, best_score, wrong_answers)
        if action != "replay":
            return


run_game()

if USE_HAND_GESTURE and hand_controller is not None:
    hand_controller.release()

pygame.quit()
sys.exit()
