"""核心逻辑冒烟测试：运行方式

    python tests/test_smoke.py

无头模式（不弹窗口）验证：实体生成回收、货车碰撞掉命计数、
哈气模式撞飞障碍且不掉命。
"""
import os
import sys

os.environ["SDL_VIDEODRIVER"] = "dummy"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame

import settings
from player import Player
from game_manager import GameManager
from obstacle import Obstacle


def run():
    pygame.init()
    pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))

    manager = GameManager()
    player = Player()
    manager.start_game("普通")
    keys = pygame.key.get_pressed()

    # 1. 跑 300 帧：障碍 / 小鱼干能正常生成与回收，过程不抛异常
    for _ in range(300):
        player.update(keys)
        manager.update(player, keys)
    assert manager.lives <= settings.MAX_LIVES

    # 2. 地面未匍匐撞上货车：掉一条命，货车撞击次数 +1
    manager.obstacles.clear()
    player.sliding = False
    player.on_ground = True
    player.invincible = 0
    lives_before = manager.lives
    truck_before = manager.truck_hit
    truck = Obstacle(player.lane, "truck", manager.speed)
    truck.rect = player.rect.copy()
    manager.obstacles.append(truck)
    manager._check_collisions(player)
    assert manager.lives == lives_before - 1
    assert manager.truck_hit == truck_before + 1

    # 3. 哈气模式下撞上大狗：障碍被撞飞，生命不再减少
    player.huff = settings.HUFF_FRAMES
    manager.obstacles.clear()
    dog = Obstacle(player.lane, "dog", manager.speed)
    dog.rect = player.rect.copy()
    manager.obstacles.append(dog)
    manager._check_collisions(player)
    assert manager.obstacles[0].flying is True
    assert manager.lives == lives_before - 1

    pygame.quit()
    print("ALL TESTS PASSED")


if __name__ == "__main__":
    run()
