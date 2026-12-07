import pygame

import settings


class Obstacle:
    """路上的障碍。

    kind:
        "truck" 货车 —— 必须匍匐才能躲过
        "dog"   大狗 —— 必须跳跃才能躲过
    """

    def __init__(self, lane, kind, speed):
        self.lane = lane
        self.x = settings.LANE_CENTERS[lane]
        self.y = -70
        self.kind = kind
        self.speed = speed
        self.w = settings.OBSTACLE_W
        self.h = settings.TRUCK_H if kind == "truck" else settings.DOG_H
        self.flying = False   # 是否被哈气撞飞
        self.fly_vy = 0.0
        self.dead = False
        self.rect = pygame.Rect(0, 0, self.w, self.h)

    def update(self, speed):
        if self.flying:
            # 被撞飞：先向上抛，再受重力落下，飞出屏幕后回收
            self.y += self.fly_vy
            self.fly_vy += 0.5
            if self.y > settings.SCREEN_HEIGHT + 100:
                self.dead = True
        else:
            self.y += speed
            if self.y > settings.SCREEN_HEIGHT + 80:
                self.dead = True
        self.rect = pygame.Rect(
            self.x - self.w / 2,
            self.y - self.h,
            self.w,
            self.h,
        )

    def hit_by_huff(self):
        """哈气模式下被猫撞到，进入撞飞状态。"""
        self.flying = True
        self.fly_vy = -8

    def draw(self, screen):
        color = settings.TRUCK_COLOR if self.kind == "truck" else settings.DOG_COLOR
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
