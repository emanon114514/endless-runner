import pygame

import settings


def main():
    pygame.init()

    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption("Endless Runner")
    clock = pygame.time.Clock()

    # 玩家方块：贴在地面上
    player_rect = pygame.Rect(
        100,
        settings.SCREEN_HEIGHT - settings.GROUND_HEIGHT - settings.PLAYER_SIZE,
        settings.PLAYER_SIZE,
        settings.PLAYER_SIZE,
    )

    running = True
    while running:
        # 1. 事件处理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # 2. 绘制
        screen.fill(settings.BG_COLOR)
        # 地面
        pygame.draw.rect(
            screen,
            settings.GROUND_COLOR,
            (0, settings.SCREEN_HEIGHT - settings.GROUND_HEIGHT,
             settings.SCREEN_WIDTH, settings.GROUND_HEIGHT),
        )
        # 玩家
        pygame.draw.rect(screen, settings.PLAYER_COLOR, player_rect)

        # 3. 刷新画面并控制帧率
        pygame.display.flip()
        clock.tick(settings.FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
