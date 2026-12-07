import pygame

import settings


class Fish:
    """奖励小鱼干，吃到后攒计数，攒满触发哈气模式。"""

    def __init__(self, lane, y=-30):
        self.lane = lane
        self.x = settings.LANE_CENTERS[lane]
        self.y = y
        self.size = 22
        self.dead = False
        self.rect = pygame.Rect(0, 0, self.size, self.size)

    def update(self, speed):
        self.y += speed
        if self.y > settings.SCREEN_HEIGHT + 40:
            self.dead = True
        self.rect = pygame.Rect(
            self.x - self.size / 2,
            self.y - self.size / 2,
            self.size,
            self.size,
        )

    def draw(self, screen):
        pygame.draw.ellipse(screen, settings.FISH_COLOR, self.rect)
