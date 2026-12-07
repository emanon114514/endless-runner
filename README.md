# Endless Runner（无尽跑酷）

## 项目目标
一个基于 Python + Pygame 的二维无尽跑酷小游戏。角色自动向前奔跑，玩家通过跳跃躲避障碍物、收集金币，存活时间越长、分数越高；撞到障碍即结束本局，并可选择难度。

## 主要功能
- 角色在地面奔跑、跳跃（重力与落地判定）
- 障碍物从右侧随机生成并向左移动，碰撞后游戏结束
- 金币收集与计分
- 开局难度选择（简单 / 普通 / 困难），对应不同速度与障碍密度
- 死亡后显示本局分数与最高分，可重新开始

> 注：功能随开发进度逐步补充。

## 运行环境
- Python 3.13
- pygame 2.6.1

## 使用方法
1. 进入项目目录，创建并激活虚拟环境（Windows PowerShell）：
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. 安装依赖：
   ```powershell
   pip install -r requirements.txt
   ```
3. 启动游戏：
   ```powershell
   python main.py
   ```

## 测试方式
- 启动程序后应弹出 800×400 窗口，显示地面与玩家方块；关闭窗口可正常退出。
- 后续模块（计分、碰撞、障碍生成）将补充对应测试或在 README 中说明验证步骤。

## 项目结构
```
endless-runner/
├── main.py            # 程序入口与主循环
├── settings.py       # 窗口、颜色、尺寸等配置
├── requirements.txt   # 第三方依赖
├── README.md
└── .gitignore
```
