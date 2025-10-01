# fufu 吃大米

一个包含经典游戏的现代化游戏合集，拥有简洁美观的用户界面。选择你的冒险：迷宫探险、扫雷游戏或贪吃蛇！

## 🎮 游戏特色

### 🌟 三款精彩游戏合一
- **迷宫冒险**：穿越充满挑战的迷宫，收集星星并到达目标点
- **现代扫雷**：经典扫雷游戏的美化重制版本
- **贪吃蛇游戏**：经典贪吃蛇游戏的现代化实现
- **现代设计**：流畅的按钮悬停动画和平滑过渡效果

### 🏃‍♂️ 迷宫冒险特色
- **完整菜单系统**：主菜单、暂停菜单、设置菜单
- **游戏状态管理**：流畅的状态切换和游戏流程
- **计分系统**：基础分数 + 时间奖励机制
- **粒子效果系统**：
  - 收集星星时的黄色粒子爆炸
  - 撞墙时的红色粒子效果
  - 完成关卡时的绿色庆祝粒子
  - 玩家移动时的蓝色轨迹粒子
- **音效管理系统**：独立的音乐和音效控制
- **5个精心设计的关卡**：逐渐增加的挑战难度

### 💣 现代扫雷特色
- **美观视觉设计**：现代配色方案和流畅动画
- **多种交互方式**：鼠标和键盘双重支持
- **流畅动画**：格子揭开动画和粒子效果
- **旗帜动画**：流畅的旗帜放置和移除效果
- **爆炸效果**：触雷时的粒子爆炸效果
- **悬停效果**：更好用户体验的视觉反馈
- **游戏统计**：时间追踪和地雷计数

### 🐍 贪吃蛇游戏特色
- **经典玩法**：传统贪吃蛇游戏机制
- **现代界面**：美观的视觉设计
- **流畅控制**：响应式键盘控制
- **得分系统**：实时得分和长度显示
- **速度递增**：随着得分增加游戏速度

### 🎮 操作控制

#### 迷宫冒险
- **WASD**：移动控制
- **ESC**：暂停/继续游戏
- **鼠标**：菜单导航

#### 扫雷游戏
- **鼠标**：左键揭开，右键标记
- **WASD/方向键**：移动光标
- **空格键**：揭开光标位置的格子
- **F键**：切换光标位置的旗帜
- **R键**：重新开始游戏
- **ESC键**：返回主菜单

#### 贪吃蛇游戏
- **WASD/方向键**：控制蛇的移动方向
- **R键**：重新开始游戏
- **H键**：显示/隐藏帮助信息
- **ESC键**：返回主菜单

### 🎯 游戏机制

#### 迷宫冒险
1. 收集所有星星（黄色圆圈）
2. 到达目标点（红色方块）
3. 避免撞墙 - 撞墙会产生反弹和音效
4. 更快完成关卡获得更高时间奖励

#### 扫雷游戏
1. 揭开所有非地雷格子获胜
2. 利用数字推断地雷位置
3. 标记可疑的地雷位置
4. 第一次点击总是安全的

#### 贪吃蛇游戏
1. 控制蛇吃食物来增长身体
2. 避免撞到墙壁或自己的身体
3. 随着长度增加，游戏速度会加快
4. 尽可能获得最高分数

## 🚀 如何运行

```bash
python main.py
```

## 📁 文件结构

- `main.py` - 主游戏循环和状态管理
- `gamemanager.py` - 迷宫游戏逻辑管理
- `minesweeper.py` - 现代扫雷游戏实现
- `snake_game.py` - 贪吃蛇游戏实现
- `player.py` - 迷宫游戏玩家控制
- `game_state.py` - 游戏状态管理
- `english_ui_manager.py` - 中文UI界面管理
- `simple_ui.py` - 现代UI组件系统
- `particle_system.py` - 粒子效果系统
- `sound_manager.py` - 音效管理系统
- `wall.py`, `star.py`, `target.py` - 迷宫游戏对象
- `config.py` - 游戏配置
- `static/maps/` - 迷宫游戏关卡文件
- `static/images/` - 图像资源
- `static/songs/` - 音频资源

## 🎯 关卡设计（迷宫冒险）

迷宫游戏包含5个难度递增的关卡：
- 第1-2关：基础迷宫布局
- 第3-4关：中等难度，更多障碍物
- 第5关：高难度，复杂路径

每个关卡都有独特的布局和挑战！

## 💣 扫雷游戏详情

- **网格大小**：20x15 格子
- **地雷数量**：40个地雷
- **难度等级**：中等难度
- **视觉风格**：现代扁平设计配流畅动画
- **粒子效果**：触雷时的爆炸效果

## 🐍 贪吃蛇游戏详情

- **游戏区域**：动态调整大小适应屏幕
- **网格大小**：20像素单位
- **游戏机制**：经典贪吃蛇规则
- **视觉效果**：现代化的蛇身和食物设计
- **速度控制**：随得分自动调整速度

## 🎨 现代UI设计

### UI组件特色
- **ModernButton**：带悬停动画和点击反馈的流畅按钮
- **ModernPanel**：带微妙阴影和圆角的简洁面板
- **渐变背景**：美丽的颜色过渡效果
- **阴影文字**：增强文字可读性
- **流畅动画**：平滑的缩放和颜色过渡

### 视觉效果
- 渐变背景色彩
- 按钮缩放动画
- 流畅颜色过渡
- 面板阴影效果
- 现代圆角设计
- 粒子爆炸效果
- 旗帜放置动画

## 🎵 音频特色

- 带音量控制的背景音乐
- 游戏动作音效
- 独立的音乐/音效开关
- 设置中的音量显示

## 🎮 Pygame技术实现

### 核心Pygame模块使用

#### 1. 基础初始化
```python
import pygame
pygame.init()                    # 初始化所有pygame模块
pygame.font.init()              # 初始化字体模块
pygame.mixer.init()             # 初始化音频模块
```

#### 2. 显示和窗口管理
```python
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # 创建游戏窗口
pygame.display.set_caption("游戏标题")                            # 设置窗口标题
pygame.display.flip()                                           # 更新整个屏幕显示
```

#### 3. 事件处理系统
```python
for event in pygame.event.get():                # 获取所有事件
    if event.type == pygame.QUIT:               # 窗口关闭事件
    elif event.type == pygame.KEYDOWN:          # 按键按下事件
    elif event.type == pygame.MOUSEBUTTONDOWN:  # 鼠标按下事件
```

#### 4. 精灵和精灵组
```python
class Player(pygame.sprite.Sprite):             # 继承Sprite类
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((width, height))    # 创建精灵图像
        self.rect = self.image.get_rect()              # 获取矩形碰撞区域

# 精灵组管理
walls = pygame.sprite.Group()                   # 创建精灵组
walls.draw(screen)                             # 绘制组中所有精灵
walls.update()                                 # 更新组中所有精灵
```

#### 5. 碰撞检测
```python
# 精灵与精灵组碰撞
pygame.sprite.spritecollide(player, walls, False)      # 检测玩家与墙壁碰撞
# 自定义碰撞检测函数
pygame.sprite.spritecollide(player, stars, True, collided_cric)
```

#### 6. 图像处理
```python
image = pygame.image.load("path/to/image.jpg")          # 加载图像
image = image.convert()                                 # 转换图像格式优化性能
scaled_image = pygame.transform.scale(image, (w, h))    # 缩放图像
```

#### 7. 字体和文本渲染
```python
font = pygame.font.Font(None, 32)                      # 创建字体对象
text_surface = font.render("文本", True, (255,255,255)) # 渲染文本
screen.blit(text_surface, (x, y))                      # 绘制文本到屏幕
```

#### 8. 音频系统
```python
# 音效
sound = pygame.mixer.Sound("sound.wav")                 # 加载音效
sound.play()                                           # 播放音效
sound.set_volume(0.5)                                  # 设置音量

# 背景音乐
pygame.mixer.music.load("music.mp3")                   # 加载背景音乐
pygame.mixer.music.play(-1)                           # 循环播放
pygame.mixer.music.set_volume(0.7)                     # 设置音量
```

#### 9. 绘图功能
```python
# 基本形状绘制
pygame.draw.rect(screen, color, rect)                   # 绘制矩形
pygame.draw.circle(screen, color, center, radius)      # 绘制圆形
pygame.draw.line(screen, color, start_pos, end_pos)    # 绘制直线
pygame.draw.polygon(screen, color, points)             # 绘制多边形
```

#### 10. 时间控制
```python
clock = pygame.time.Clock()                            # 创建时钟对象
dt = clock.tick(FPS) / 1000.0                         # 控制帧率并获取时间增量
current_time = pygame.time.get_ticks()                # 获取当前时间（毫秒）
```

#### 11. 输入处理
```python
keys = pygame.key.get_pressed()                        # 获取当前按键状态
if keys[pygame.K_w]:                                   # 检查W键是否被按下
mouse_pos = pygame.mouse.get_pos()                     # 获取鼠标位置
```

#### 12. Surface和透明度
```python
surface = pygame.Surface((width, height), pygame.SRCALPHA)  # 创建支持透明的Surface
surface.set_alpha(128)                                     # 设置透明度
surface.fill((255, 0, 0, 100))                           # 填充带透明度的颜色
```

### 项目中的高级Pygame技术

#### 1. 粒子系统实现
- 使用`pygame.math.Vector2`进行向量计算
- 动态创建和销毁粒子对象
- 实时更新粒子位置和生命周期

#### 2. 状态机管理
- 使用枚举(`Enum`)管理游戏状态
- 状态间的平滑切换
- 状态相关的事件处理

#### 3. 现代UI组件
- 自定义按钮类with悬停效果
- 渐变背景绘制
- 阴影文字渲染

#### 4. 音频管理
- 多通道音效播放
- 音量控制和开关
- 音效与音乐的独立管理

#### 5. 动画系统
- 基于时间的平滑动画
- 缓动函数实现
- 多种视觉效果组合

这个项目展示了Pygame在2D游戏开发中的强大功能，从基础的图形绘制到复杂的游戏逻辑，都有完整的实现示例。

---

享受简洁现代的游戏体验！🎮✨