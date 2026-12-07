import random

import pygame

import settings
from obstacle import Obstacle
from fish import Fish


class GameManager:
    """管理游戏状态、难度、实体生成、碰撞判定与结算统计。"""

    # 彩蛋秘籍按键序列
    CHEAT_KONAMI = [
        pygame.K_UP, pygame.K_DOWN, pygame.K_UP, pygame.K_DOWN,
        pygame.K_LEFT, pygame.K_RIGHT, pygame.K_LEFT, pygame.K_RIGHT,
        pygame.K_b, pygame.K_a,
    ]
    CHEAT_SECRET = [
        pygame.K_s, pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4,
    ]

    def __init__(self):
        self.state = "MENU"  # MENU / PLAYING / PAUSED / GAMEOVER
        self.difficulty = "普通"
        self.reset_stats()

    def reset_stats(self):
        self.lives = settings.MAX_LIVES
        self.distance = 0.0
        self.huff_count = 0
        self.dog_bitten = 0
        self.truck_hit = 0
        self.fish_eaten = 0
        self.fish_pending = 0  # 距离下次哈气还差几条小鱼干
        self.obstacles = []
        self.fishes = []
        self.spawn_timer = 0
        self.fish_timer = 0
        self.speed = settings.DIFFICULTIES[self.difficulty]["speed"]
        # 彩蛋秘籍：按键缓冲、是否已用、哈气状态标签
        self.key_buffer = []
        self.konami_used = False
        self.secret_used = False
        self.huff_label = "哈气无敌"

    def start_game(self, difficulty):
        self.difficulty = difficulty
        self.reset_stats()
        self.state = "PLAYING"

    def pause(self):
        if self.state == "PLAYING":
            self.state = "PAUSED"

    def resume(self):
        if self.state == "PAUSED":
            self.state = "PLAYING"

    def back_to_menu(self):
        self.state = "MENU"

    def _match_sequence(self, sequence):
        """判断按键缓冲末尾是否匹配给定秘籍序列。"""
        return (len(self.key_buffer) >= len(sequence)
                and self.key_buffer[-len(sequence):] == sequence)

    def register_key(self, key, player):
        """记录一次按键，匹配到秘籍则触发效果；两条秘籍单局各只能触发一次。"""
        self.key_buffer.append(key)
        max_len = max(len(self.CHEAT_KONAMI), len(self.CHEAT_SECRET))
        if len(self.key_buffer) > max_len:
            self.key_buffer = self.key_buffer[-max_len:]

        if not self.konami_used and self._match_sequence(self.CHEAT_KONAMI):
            self.lives = settings.CHEAT_LIVES
            self.konami_used = True
        elif not self.secret_used and self._match_sequence(self.CHEAT_SECRET):
            player.huff = settings.HUFF_FRAMES
            self.huff_count += 1
            self.huff_label = "卡墙"  # 仅当次哈气显示
            self.secret_used = True

    def _spawn_obstacle(self):
        lane = random.randrange(len(settings.LANE_CENTERS))
        kind = random.choice(["truck", "dog"])
        self.obstacles.append(Obstacle(lane, kind, self.speed))

    def _spawn_fish(self):
        lane = random.randrange(len(settings.LANE_CENTERS))
        self.fishes.append(Fish(lane))

    def _damage(self, player, counter_key):
        """掉一条命并记录对应伤害次数；生命归零则结束本局。"""
        self.lives -= 1
        if counter_key == "truck":
            self.truck_hit += 1
        else:
            self.dog_bitten += 1
        player.invincible = settings.INVINCIBLE_FRAMES
        if self.lives <= 0:
            self.state = "GAMEOVER"

    def _check_collisions(self, player):
        # 障碍碰撞
        for obstacle in self.obstacles:
            if obstacle.dead or not obstacle.rect.colliderect(player.rect):
                continue

            # 哈气模式：直接撞飞障碍，不掉命
            if player.is_huffing():
                obstacle.hit_by_huff()
                continue

            # 受伤无敌帧内不再判定
            if player.invincible > 0:
                continue

            if obstacle.kind == "truck":
                # 货车必须匍匐；没趴着才算被撞
                if not player.sliding:
                    self._damage(player, "truck")
            else:
                # 大狗必须跳跃；没离地才算被嚼
                if player.on_ground:
                    self._damage(player, "dog")

        # 小鱼干碰撞
        for fish in self.fishes:
            if fish.dead or not fish.rect.colliderect(player.rect):
                continue
            # 哈气无敌期间不吃小鱼干，不能续杯
            if player.is_huffing():
                continue
            fish.dead = True
            self.fish_eaten += 1
            self.fish_pending += 1
            if self.fish_pending >= settings.FISH_PER_HUFF:
                player.huff = settings.HUFF_FRAMES
                self.huff_count += 1
                self.fish_pending = 0
                self.huff_label = "哈气无敌"

    def update(self, player, keys):
        if self.state != "PLAYING":
            return

        diff = settings.DIFFICULTIES[self.difficulty]

        # 随里程缓慢提速，上限为初始速度 +1.5
        self.speed = min(self.speed + 0.001, diff["speed"] + 1.5)
        self.distance += self.speed * 0.05

        # 障碍 / 小鱼干生成调度
        self.spawn_timer += 1
        if self.spawn_timer >= diff["spawn_gap"]:
            self.spawn_timer = 0
            self._spawn_obstacle()

        self.fish_timer += 1
        if self.fish_timer >= diff["fish_gap"]:
            self.fish_timer = 0
            self._spawn_fish()

        # 更新实体并回收出界对象
        for obstacle in self.obstacles:
            obstacle.update(self.speed)
        self.obstacles = [o for o in self.obstacles if not o.dead]

        for fish in self.fishes:
            fish.update(self.speed)
        self.fishes = [f for f in self.fishes if not f.dead]

        self._check_collisions(player)
