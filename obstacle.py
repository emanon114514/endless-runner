import pygame

import settings
import assets


class Obstacle:
    """路上的障碍。

    kind:
        "truck" 货车 —— 必须匍匐才能躲过
        "dog"   大狗 —— 必须跳跃才能躲过
    """

    # 两类障碍的正常 / 被哈气贴图
    IMAGES = {
        "truck": ("truck_normal.png", "truck_hit.png"),
        "dog": ("dog_normal.png", "dog_hit.png"),
    }

    def __init__(self, lane, kind, speed):
        self.lane = lane
        self.x = settings.LANE_CENTERS[lane]
        self.y = -70
        self.kind = kind
        self.speed = speed
        self.w = settings.OBSTACLE_W
        self.h = settings.TRUCK_H if kind == "truck" else settings.DOG_H
        self.flying = False   # 是否被哈气撞飞
        self.dead = False
        self.rect = pygame.Rect(0, 0, self.w, self.h)

    def update(self, speed):
        if self.flying:
            # 被哈气撞飞：直接向上快速飞出跑道，不在车道停留
            self.y -= 14
            if self.y < -220:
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
        """哈气模式下被猫撞到，进入撞飞状态并切换被哈气贴图。"""
        self.flying = True

    def _image_name(self):
        normal, hit = self.IMAGES[self.kind]
        return hit if self.flying else normal

    def draw(self, screen):
        img = assets.scale_to_width(assets.load_image(self._image_name()), self.w)
        screen.blit(img, (self.x - img.get_width() / 2, self.y - img.get_height()))
