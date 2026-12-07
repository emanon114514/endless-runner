# 窗口与游戏基础配置

# 窗口尺寸
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 520
FPS = 60

# 颜色（RGB）
BG_COLOR = (28, 30, 38)
ROAD_COLOR = (52, 55, 66)
LINE_COLOR = (120, 124, 138)
CAT_COLOR = (240, 170, 80)
CAT_HUFF_COLOR = (255, 220, 120)
TRUCK_COLOR = (90, 140, 210)
DOG_COLOR = (150, 110, 80)
FISH_COLOR = (235, 235, 235)
TEXT_COLOR = (235, 235, 235)
SUB_TEXT_COLOR = (170, 174, 186)

# 三车道中心 x 坐标（左 / 中 / 右）
LANE_CENTERS = [200, 400, 600]
ROAD_TOP = 60  # 路面顶部 y 坐标

# 玩家贴地时的底边 y 坐标
PLAYER_Y = SCREEN_HEIGHT - 110

# 玩家尺寸
PLAYER_W = 50
PLAYER_H = 56
PLAYER_SLIDE_H = 30  # 匍匐时的高度

# 跳跃物理
GRAVITY = 0.8
JUMP_SPEED = -14

# 生命
MAX_LIVES = 9
INVINCIBLE_FRAMES = 60  # 受伤后无敌帧（1 秒 @60fps）
CHEAT_LIVES = 30         # 彩蛋秘籍触发后的生命值

# 小鱼干 / 哈气模式
FISH_PER_HUFF = 3      # 攒满几条小鱼干触发哈气
HUFF_FRAMES = 300      # 哈气无敌时长（5 秒 @60fps）

# 障碍尺寸
OBSTACLE_W = 64
TRUCK_H = 56
DOG_H = 34

# 三档难度：初始速度(像素/帧)、障碍间隔(帧)、小鱼干间隔(帧)
DIFFICULTIES = {
    "简单": {"speed": 3.0, "spawn_gap": 95, "fish_gap": 115},
    "普通": {"speed": 4.0, "spawn_gap": 72, "fish_gap": 90},
    "困难": {"speed": 5.0, "spawn_gap": 56, "fish_gap": 75},
}
DIFFICULTY_NAMES = ["简单", "普通", "困难"]
