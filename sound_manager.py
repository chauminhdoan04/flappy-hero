# -*- coding: utf-8 -*-
"""
Sound Manager for Flappy Hero Game
Manages background music, sound effects, and volume control
"""
import pygame
import os


class SoundManager:
    """Quản lý âm thanh cho game"""

    def __init__(self, enabled=True, volume=0.7):
        """
        Khởi tạo Sound Manager
        
        Args:
            enabled: Bật/tắt âm thanh (mặc định: True)
            volume: Mức âm lượng từ 0.0 đến 1.0 (mặc định: 0.7)
        """
        self.enabled = enabled
        self.volume = max(0.0, min(1.0, volume))
        self.sounds = {}
        self.music_channel = None
        self.sfx_channels = [None] * 4  # 4 channels cho sound effects

        # Tìm và load các file âm thanh nếu có
        self._load_sounds()

    def _load_sounds(self):
        """Load các file âm thanh từ thư mục"""
        sound_files = {
            'button_click': 'assets/sounds/button_click.wav',
            'flap': 'assets/sounds/flap.wav',
            'coin': 'assets/sounds/coin.wav',
            'pipe_pass': 'assets/sounds/pipe_pass.wav',
            'game_over': 'assets/sounds/game_over.wav',
            'win': 'assets/sounds/win.wav',
            'background': 'assets/sounds/background.wav',
        }

        for sound_name, sound_path in sound_files.items():
            # Kiểm tra xem file tồn tại hay không
            if os.path.exists(sound_path):
                try:
                    if sound_name == 'background':
                        # Load music
                        pygame.mixer.music.load(sound_path)
                    else:
                        # Load sound effects
                        sound = pygame.mixer.Sound(sound_path)
                        sound.set_volume(self.volume)
                        self.sounds[sound_name] = sound
                except Exception as e:
                    print(f"Warning: Không thể load {sound_path}: {e}")
            else:
                # In ra warning nhưng không dừng chương trình
                print(f"Info: File âm thanh không tìm thấy: {sound_path}")

    def set_volume(self, volume):
        """
        Đặt mức âm lượng (0.0 - 1.0)
        
        Args:
            volume: Mức âm lượng mới
        """
        self.volume = max(0.0, min(1.0, volume))
        
        # Cập nhật volume cho tất cả sound effects
        for sound in self.sounds.values():
            sound.set_volume(self.volume)
        
        # Cập nhật volume cho music
        pygame.mixer.music.set_volume(self.volume)

    def set_enabled(self, enabled):
        """
        Bật/tắt âm thanh
        
        Args:
            enabled: True để bật, False để tắt
        """
        self.enabled = enabled
        
        if not enabled:
            pygame.mixer.stop()
            pygame.mixer.music.stop()
        elif pygame.mixer.music.get_busy():
            # Nếu đã có nhạc nền đang phát, tiếp tục
            pass

    def is_enabled(self):
        """Kiểm tra âm thanh có được bật không"""
        return self.enabled

    def play_sound(self, sound_name):
        """
        Phát âm thanh
        
        Args:
            sound_name: Tên âm thanh cần phát
        """
        if not self.enabled or sound_name not in self.sounds:
            return

        try:
            sound = self.sounds[sound_name]
            # Tìm channel trống để phát sound
            for i, channel in enumerate(self.sfx_channels):
                if channel is None or not channel.get_busy():
                    self.sfx_channels[i] = pygame.mixer.find_channel()
                    if self.sfx_channels[i]:
                        self.sfx_channels[i].play(sound)
                    break
        except Exception as e:
            print(f"Lỗi phát âm thanh {sound_name}: {e}")

    def play_background_music(self, loops=-1):
        """
        Phát nhạc nền (lặp lại vô hạn)
        
        Args:
            loops: Số lần lặp (-1 = vô hạn)
        """
        if not self.enabled or not os.path.exists('assets/sounds/background.wav'):
            return

        try:
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.play(loops)
        except Exception as e:
            print(f"Lỗi phát nhạc nền: {e}")

    def stop_background_music(self):
        """Dừng nhạc nền"""
        try:
            pygame.mixer.music.stop()
        except Exception as e:
            print(f"Lỗi dừng nhạc nền: {e}")

    def stop_all(self):
        """Dừng tất cả âm thanh"""
        try:
            pygame.mixer.stop()
            pygame.mixer.music.stop()
        except Exception as e:
            print(f"Lỗi dừng tất cả âm thanh: {e}")

    def get_volume(self):
        """Lấy mức âm lượng hiện tại"""
        return self.volume

    # Các phương thức tiện dụng cho từng loại âm thanh
    def play_button_click(self):
        """Phát âm thanh khi nhấn nút"""
        self.play_sound('button_click')

    def play_flap(self):
        """Phát âm thanh khi bay"""
        self.play_sound('flap')

    def play_coin(self):
        """Phát âm thanh ăn đạn/ammo"""
        self.play_sound('coin')

    def play_pipe_pass(self):
        """Phát âm thanh vượt qua ống"""
        self.play_sound('pipe_pass')

    def play_game_over(self):
        """Phát âm thanh game over"""
        self.play_sound('game_over')

    def play_win(self):
        """Phát âm thanh thắng"""
        self.play_sound('win')
