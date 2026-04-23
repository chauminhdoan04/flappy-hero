# -*- coding: utf-8 -*-
"""
Generate simple sound effects for Flappy Hero game
Run this once to create the audio files
"""
import os
import wave
import math


def create_sound_dir():
    """Tạo thư mục sounds nếu chưa tồn tại"""
    os.makedirs("assets/sounds", exist_ok=True)


def generate_beep(frequency, duration_ms, sample_rate=22050):
    """
    Tạo âm thanh beep đơn giản
    
    Args:
        frequency: Tần số (Hz)
        duration_ms: Thời lượng (mili giây)
        sample_rate: Tần số lấy mẫu (Hz)
    
    Returns:
        bytes: dữ liệu âm thanh 16-bit
    """
    duration_s = duration_ms / 1000.0
    samples = int(sample_rate * duration_s)
    
    audio_data = []
    
    for i in range(samples):
        t = i / sample_rate
        # Tạo sóng sin
        sample = math.sin(2 * math.pi * frequency * t)
        
        # Thêm envelope (fade in/out)
        fade_samples = int(sample_rate * 0.01)  # 10ms fade
        if i < fade_samples:
            envelope = i / fade_samples
        elif i > samples - fade_samples:
            envelope = (samples - i) / fade_samples
        else:
            envelope = 1.0
        
        sample = sample * envelope * 0.3  # Giảm volume
        
        # Convert to 16-bit
        sample_int = int(sample * 32767)
        sample_int = max(-32768, min(32767, sample_int))
        
        # Little-endian 16-bit
        audio_data.append(sample_int & 0xFF)
        audio_data.append((sample_int >> 8) & 0xFF)
    
    return bytes(audio_data)


def generate_melody(frequencies_and_durations, sample_rate=22050):
    """
    Tạo melody từ danh sách tần số và thời lượng
    
    Args:
        frequencies_and_durations: List của (frequency, duration_ms)
        sample_rate: Tần số lấy mẫu
    
    Returns:
        bytes: dữ liệu âm thanh 16-bit
    """
    audio_parts = []
    
    for frequency, duration_ms in frequencies_and_durations:
        beep = generate_beep(frequency, duration_ms, sample_rate)
        audio_parts.append(beep)
    
    # Nối các phần lại
    return b''.join(audio_parts)


def save_sound(filename, audio_data, sample_rate=22050):
    """
    Lưu âm thanh vào file WAV
    
    Args:
        filename: Đường dẫn file
        audio_data: bytes chứa dữ liệu âm thanh
        sample_rate: Tần số lấy mẫu
    """
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio_data)
    
    print(f"✓ Tạo {filename}")


def create_all_sounds():
    """Tạo tất cả sound effects"""
    create_sound_dir()
    
    # 1. Button click: bleep ngắn
    button_sound = generate_beep(600, 100)
    save_sound("assets/sounds/button_click.wav", button_sound)
    
    # 2. Flap: beep trung bình
    flap_sound = generate_beep(800, 150)
    save_sound("assets/sounds/flap.wav", flap_sound)
    
    # 3. Coin/Ammo: beep cao
    coin_sound = generate_melody([
        (1000, 150),
        (1200, 150)
    ])
    save_sound("assets/sounds/coin.wav", coin_sound)
    
    # 4. Pipe pass: âm thanh tăng dần
    pipe_pass = generate_melody([
        (800, 100),
        (1000, 100)
    ])
    save_sound("assets/sounds/pipe_pass.wav", pipe_pass)
    
    # 5. Game Over: âm thanh giảm dần (buồn)
    game_over = generate_melody([
        (800, 200),
        (600, 200),
        (400, 300)
    ])
    save_sound("assets/sounds/game_over.wav", game_over)
    
    # 6. Win: âm thanh vui (tăng cao)
    win_sound = generate_melody([
        (800, 150),
        (1000, 150),
        (1200, 200)
    ])
    save_sound("assets/sounds/win.wav", win_sound)
    
    # 7. Background music: melody đơn giản lặp lại
    background = generate_melody([
        (400, 200),
        (500, 200),
        (600, 200),
        (700, 400),
        (600, 200),
        (500, 200),
        (400, 400)
    ])
    save_sound("assets/sounds/background.wav", background)
    
    print("\n✓ Đã tạo tất cả audio files!")


if __name__ == "__main__":
    create_all_sounds()

