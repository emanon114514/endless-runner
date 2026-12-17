import os
import sys

import pygame

# 打包后（PyInstaller onefile）资源解压到 sys._MEIPASS；开发时在脚本同级目录
if getattr(sys, "frozen", False):
    RESOURCE_DIR = sys._MEIPASS
else:
    RESOURCE_DIR = os.path.dirname(os.path.abspath(__file__))

IMG_DIR = os.path.join(RESOURCE_DIR, "assets", "images")
AUDIO_DIR = os.path.join(RESOURCE_DIR, "assets", "audio")
FONT_DIR = os.path.join(RESOURCE_DIR, "assets", "fonts")
_cache = {}


def load_image(name):
    """加载图片并缓存，保留透明通道。"""
    if name not in _cache:
        _cache[name] = pygame.image.load(os.path.join(IMG_DIR, name)).convert_alpha()
    return _cache[name]


def scale_to_width(img, width):
    """按目标宽度等比缩放，高度按原图比例计算。"""
    ratio = width / img.get_width()
    height = max(1, int(img.get_height() * ratio))
    return pygame.transform.smoothscale(img, (width, height))
