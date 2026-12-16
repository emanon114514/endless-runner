import pygame

import settings
import assets


class Player:
    """猫主角：负责车道切换、跳跃、匍匐、受伤无敌帧与哈气状态。"""

    def __init__(self):
        self.lane = 1  # 初始在中间车道
        self.x = settings.LANE_CENTERS[self.lane]
        self.y = settings.PLAYER_Y  # 底边 y 坐标
        self.w = settings.PLAYER_W
        self.h = settings.PLAYER_H
        self.vy = 0.0
        self.on_ground = True
        self.sliding = False
        self.invincible = 0  # 受伤无敌帧剩余
        self.huff = 0        # 哈气模式剩余帧
        self.rect = pygame.Rect(0, 0, self.w, self.h)

    def move_lane(self, direction):
        """左右换道，direction 为 -1（左）或 +1（右），不允许跨出车道范围。"""
        new_lane = self.lane + direction
        if 0 <= new_lane < len(settings.LANE_CENTERS):
            self.lane = new_lane

    def jump(self):
        """只有落地时才能起跳。"""
        if self.on_ground:
            self.vy = settings.JUMP_SPEED
            self.on_ground = False

    def is_huffing(self):
        return self.huff > 0

    def _image_name(self):
        """按当前状态选贴图：哈气 > 受击 > 跳跃 > 爬行 > 正常。"""
        if self.huff > 0:
            return "cat_huff.png"
        if self.invincible > 0:
            return "cat_hurt.png"
        if not self.on_ground:
            return "cat_jump.png"
        if self.sliding:
            return "cat_slide.png"
        return "cat_normal.png"

    def update(self, keys):
        # 1. 车道平滑滑动到目标车道中心
        target_x = settings.LANE_CENTERS[self.lane]
        self.x += (target_x - self.x) * 0.25

        # 2. 匍匐：按住下方向键保持趴着，松开起身
        self.sliding = bool(keys[pygame.K_DOWN])
        self.h = settings.PLAYER_SLIDE_H if self.sliding else settings.PLAYER_H

        # 3. 跳跃重力
        if not self.on_ground:
            self.y += self.vy
            self.vy += settings.GRAVITY
            if self.y >= settings.PLAYER_Y:
                self.y = settings.PLAYER_Y
                self.vy = 0
                self.on_ground = True

        # 4. 计时器递减
        if self.invincible > 0:
            self.invincible -= 1
        if self.huff > 0:
            self.huff -= 1

        # 5. 刷新碰撞矩形（矩形顶边 = 底边 - 高度）
        self.rect = pygame.Rect(
            self.x - self.w / 2,
            self.y - self.h,
            self.w,
            self.h,
        )

    def draw(self, screen):
        img = assets.scale_to_width(assets.load_image(self._image_name()), self.w)
        screen.blit(img, (self.x - img.get_width() / 2, self.y - img.get_height()))
