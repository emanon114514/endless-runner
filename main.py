import os

import pygame

import settings
import assets
from player import Player
from game_manager import GameManager

# 字体缓存：避免每帧重复加载
_font_cache = {}

# 背景音乐路径
BGM_PATH = os.path.join(assets.AUDIO_DIR, "bgm.mp3")


def get_font(size):
    if size not in _font_cache:
        font_path = os.path.join(assets.FONT_DIR, "simhei.ttf")
        try:
            if os.path.exists(font_path):
                # 直接加载打包进包的字体文件，不走系统字体枚举，避免打包后 SysFont 崩溃
                _font_cache[size] = pygame.font.Font(font_path, size)
            else:
                _font_cache[size] = pygame.font.SysFont("microsoft yahei", size)
        except Exception:
            _font_cache[size] = pygame.font.Font(None, size)
    return _font_cache[size]


def draw_text(screen, text, size, x, y, color=settings.TEXT_COLOR, center=False):
    surf = get_font(size).render(text, True, color)
    rect = surf.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surf, rect)


def draw_background(screen, bg_img):
    """绘制铺满窗口的道路背景。"""
    screen.blit(bg_img, (0, 0))


def draw_hud(screen, manager, player):
    # 生命与里程
    draw_text(screen, f"生命: {manager.lives}", 24, 20, 16)
    draw_text(screen, f"里程: {int(manager.distance)} 米", 24, 20, 50)
    # 小鱼干进度
    draw_text(
        screen,
        f"小鱼干 {manager.fish_pending}/{settings.FISH_PER_HUFF}",
        24, 20, 84,
    )
    # 哈气状态
    if player.is_huffing():
        remain = player.huff // settings.FPS + 1
        draw_text(screen, f"{manager.huff_label} {remain} 秒", 24, 600, 16,
                  settings.CAT_HUFF_COLOR)


def draw_menu(screen, menu_index):
    draw_text(screen, "神喵逃亡", 56, settings.SCREEN_WIDTH // 2, 140, center=True)
    draw_text(screen, "三车道无尽跑酷", 26, settings.SCREEN_WIDTH // 2, 200,
              settings.SUB_TEXT_COLOR, center=True)

    for i, name in enumerate(settings.DIFFICULTY_NAMES):
        color = settings.CAT_HUFF_COLOR if i == menu_index else settings.TEXT_COLOR
        draw_text(screen, name, 32, settings.SCREEN_WIDTH // 2, 280 + i * 50,
                  color, center=True)

    draw_text(screen, "↑↓ 选择难度，回车开始", 22,
              settings.SCREEN_WIDTH // 2, 470, settings.SUB_TEXT_COLOR, center=True)


def draw_paused(screen, pause_index):
    # 半透明遮罩
    overlay = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    overlay.set_alpha(180)
    overlay.fill(settings.BG_COLOR)
    screen.blit(overlay, (0, 0))

    draw_text(screen, "已暂停", 44, settings.SCREEN_WIDTH // 2, 150, center=True)
    options = ["继续游戏", "回到主菜单"]
    for i, text in enumerate(options):
        color = settings.CAT_HUFF_COLOR if i == pause_index else settings.TEXT_COLOR
        draw_text(screen, text, 30, settings.SCREEN_WIDTH // 2, 250 + i * 55,
                  color, center=True)
    draw_text(screen, "↑↓ 选择，回车确认", 20,
              settings.SCREEN_WIDTH // 2, 430, settings.SUB_TEXT_COLOR, center=True)


def draw_gameover(screen, manager):
    draw_text(screen, "本局结束", 44, settings.SCREEN_WIDTH // 2, 90, center=True)

    lines = [
        f"里程: {int(manager.distance)} 米",
        f"哈气次数: {manager.huff_count}",
        f"被大狗嚼: {manager.dog_bitten} 次",
        f"被货车撞: {manager.truck_hit} 次",
        f"吃到小鱼干: {manager.fish_eaten} 条",
    ]
    for i, line in enumerate(lines):
        draw_text(screen, line, 28, settings.SCREEN_WIDTH // 2, 170 + i * 48,
                  center=True)

    draw_text(screen, "回车 返回主菜单", 22,
              settings.SCREEN_WIDTH // 2, 450, settings.SUB_TEXT_COLOR, center=True)


def main():
    pygame.init()
    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption("神喵逃亡 - 三车道跑酷")
    clock = pygame.time.Clock()

    # 音频初始化：加载背景音乐，开局后循环播放
    pygame.mixer.init()
    pygame.mixer.music.load(BGM_PATH)
    muted = False

    bg_img = pygame.transform.smoothscale(
        assets.load_image("bg.jpg"),
        (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT),
    )

    manager = GameManager()
    player = Player()
    menu_index = 1      # 菜单当前选中的难度
    pause_index = 0     # 暂停菜单当前选中项

    running = True
    while running:
        keys = pygame.key.get_pressed()

        # ---------- 事件处理 ----------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if manager.state == "MENU":
                    if event.key in (pygame.K_UP, pygame.K_LEFT):
                        menu_index = (menu_index - 1) % len(settings.DIFFICULTY_NAMES)
                    elif event.key in (pygame.K_DOWN, pygame.K_RIGHT):
                        menu_index = (menu_index + 1) % len(settings.DIFFICULTY_NAMES)
                    elif event.key == pygame.K_RETURN:
                        difficulty = settings.DIFFICULTY_NAMES[menu_index]
                        player = Player()
                        manager.start_game(difficulty)
                        pygame.mixer.music.play(-1)

                elif manager.state == "PLAYING":
                    manager.register_key(event.key, player)
                    if event.key == pygame.K_LEFT:
                        player.move_lane(-1)
                    elif event.key == pygame.K_RIGHT:
                        player.move_lane(1)
                    elif event.key == pygame.K_UP:
                        player.jump()
                    elif event.key == pygame.K_m:
                        muted = not muted
                        pygame.mixer.music.set_volume(0 if muted else 1.0)
                    elif event.key in (pygame.K_ESCAPE, pygame.K_p):
                        manager.pause()

                elif manager.state == "PAUSED":
                    if event.key in (pygame.K_UP, pygame.K_LEFT):
                        pause_index = (pause_index - 1) % 2
                    elif event.key in (pygame.K_DOWN, pygame.K_RIGHT):
                        pause_index = (pause_index + 1) % 2
                    elif event.key == pygame.K_RETURN:
                        if pause_index == 0:
                            manager.resume()
                        else:
                            manager.back_to_menu()
                    elif event.key in (pygame.K_ESCAPE, pygame.K_p):
                        manager.resume()

                elif manager.state == "GAMEOVER":
                    if event.key == pygame.K_RETURN:
                        manager.back_to_menu()

        # ---------- 逻辑更新 ----------
        if manager.state == "PLAYING":
            player.update(keys)
            manager.update(player, keys)

        # 结算或回到主菜单时停止背景音乐
        if manager.state in ("GAMEOVER", "MENU") and pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()

        # ---------- 绘制 ----------
        screen.fill(settings.BG_COLOR)

        if manager.state == "MENU":
            draw_menu(screen, menu_index)

        elif manager.state == "PLAYING":
            draw_background(screen, bg_img)
            for fish in manager.fishes:
                fish.draw(screen)
            for obstacle in manager.obstacles:
                obstacle.draw(screen)
            player.draw(screen)
            draw_hud(screen, manager, player)

        elif manager.state == "PAUSED":
            draw_background(screen, bg_img)
            for fish in manager.fishes:
                fish.draw(screen)
            for obstacle in manager.obstacles:
                obstacle.draw(screen)
            player.draw(screen)
            draw_paused(screen, pause_index)

        elif manager.state == "GAMEOVER":
            draw_gameover(screen, manager)

        pygame.display.flip()
        clock.tick(settings.FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
