# -*- coding: utf-8 -*-
"""
Vietnamese Font Support Module
Hỗ trợ hiển thị tiếng Việt trong Pygame
"""
import pygame

def get_font(size):
    """
    Lấy font hệ thống hỗ trợ tiếng Việt
    
    Args:
        size: Kích thước font (pixel)
    
    Returns:
        pygame.font.Font object
    """
    try:
        # Ưu tiên Tahoma (có sẵn trên Windows và hỗ trợ tiếng Việt)
        return pygame.font.SysFont("tahoma", size)
    except:
        try:
            # Fallback sang Arial
            return pygame.font.SysFont("arial", size)
        except:
            # Fallback cuối cùng - font mặc định
            return pygame.font.Font(None, size)
