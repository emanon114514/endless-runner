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
from fish import Fish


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

    # 4. Konami 秘籍：生命设为 30，单局只触发一次
    for k in manager.CHEAT_KONAMI:
        manager.register_key(k, player)
    assert manager.lives == settings.CHEAT_LIVES
    assert manager.konami_used is True
    for k in manager.CHEAT_KONAMI:
        manager.register_key(k, player)
    assert manager.lives == settings.CHEAT_LIVES  # 不重复触发

    # 5. Secret 秘籍 S1234：触发哈气、标签“卡墙”，单局只触发一次
    huff_before = manager.huff_count
    for k in manager.CHEAT_SECRET:
        manager.register_key(k, player)
    assert player.huff > 0
    assert manager.huff_label == "卡墙"
    assert manager.secret_used is True
    assert manager.huff_count == huff_before + 1
    for k in manager.CHEAT_SECRET:
        manager.register_key(k, player)
    assert manager.huff_count == huff_before + 1  # 不重复触发

    # 6. 哈气期间小鱼干不被拾取、不计数
    fish = Fish(player.lane, player.y)
    fish.rect = player.rect.copy()
    manager.fishes.append(fish)
    pending_before = manager.fish_pending
    manager._check_collisions(player)
    assert fish.dead is False
    assert manager.fish_pending == pending_before

    pygame.quit()
    print("ALL TESTS PASSED")


if __name__ == "__main__":
    run()
