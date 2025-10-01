import pygame
import random
import math
from simple_ui import ModernButton, ModernPanel, draw_gradient_background, draw_text_with_shadow

class SnakeGame:
    def __init__(self, screen, sound_manager=None):
        """初始化贪吃蛇游戏"""
        self.screen = screen
        self.sound_manager = sound_manager
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        
        # 游戏设置
        self.grid_size = 20
        self.grid_width = (self.screen_width - 200) // self.grid_size
        self.grid_height = (self.screen_height - 200) // self.grid_size
        
        # 游戏区域位置
        self.game_area_width = self.grid_width * self.grid_size
        self.game_area_height = self.grid_height * self.grid_size
        self.game_x = (self.screen_width - self.game_area_width) // 2
        self.game_y = 100
        
        # 字体
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        # 颜色
        self.colors = {
            'bg': (30, 40, 60),
            'game_bg': (20, 25, 35),
            'snake': (100, 200, 100),
            'snake_head': (150, 255, 150),
            'food': (255, 100, 100),
            'border': (100, 120, 160),
            'text': (255, 255, 255),
            'score': (255, 255, 100)
        }
        
        # UI按钮
        self.restart_button = ModernButton(50, 20, 100, 40, "Restart", (70, 130, 180))
        self.back_button = ModernButton(self.screen_width - 120, 20, 80, 40, "Back", (120, 120, 120))
        
        # 控制提示
        self.show_controls = True
        self.controls_alpha = 255
        
        # 贪吃蛇游戏不需要连续按键支持
        
        self.new_game()
    
    def new_game(self):
        """开始新游戏"""
        # 蛇的初始位置（游戏区域中心）
        start_x = self.grid_width // 2
        start_y = self.grid_height // 2
        
        self.snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
        self.direction = (1, 0)  # 向右
        self.next_direction = (1, 0)
        
        self.score = 0
        self.game_over = False
        self.game_won = False
        
        # 生成第一个食物
        self.generate_food()
        
        # 游戏速度
        self.move_timer = 0
        self.move_delay = 150  # 毫秒
        
        # 动画效果
        self.food_pulse = 0
        self.snake_segments_animation = []
        
    def generate_food(self):
        """生成食物"""
        while True:
            food_x = random.randint(0, self.grid_width - 1)
            food_y = random.randint(0, self.grid_height - 1)
            if (food_x, food_y) not in self.snake:
                self.food = (food_x, food_y)
                break
    
    def update(self, dt):
        """更新游戏状态"""
        # 更新按钮
        self.restart_button.update(dt)
        self.back_button.update(dt)
        
        if self.game_over:
            return
        
        # 贪吃蛇不需要连续按键处理，只需要事件处理即可
        
        # 更新移动计时器
        self.move_timer += dt * 1000  # 转换为毫秒
        
        if self.move_timer >= self.move_delay:
            self.move_timer = 0
            self.move_snake()
        
        # 更新动画
        self.food_pulse += dt * 5
        
        # 控制提示保持显示（不自动渐隐）
    
    
    def move_snake(self):
        """移动蛇"""
        # 更新方向
        self.direction = self.next_direction
        
        # 计算新的头部位置
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        # 检查边界碰撞
        if (new_head[0] < 0 or new_head[0] >= self.grid_width or
            new_head[1] < 0 or new_head[1] >= self.grid_height):
            self.game_over = True
            # 播放撞墙音效
            if self.sound_manager:
                self.sound_manager.play_crash_sound()
            return
        
        # 检查自身碰撞
        if new_head in self.snake:
            self.game_over = True
            # 播放撞墙音效
            if self.sound_manager:
                self.sound_manager.play_crash_sound()
            return
        
        # 移动蛇
        self.snake.insert(0, new_head)
        
        # 检查是否吃到食物
        if new_head == self.food:
            self.score += 10
            # 播放吃食物音效（fufu吃大米的感觉）
            if self.sound_manager:
                self.sound_manager.play_eat_sound()
            self.generate_food()
            # 增加游戏速度
            self.move_delay = max(80, self.move_delay - 2)
            
            # 检查胜利条件
            if len(self.snake) >= self.grid_width * self.grid_height * 0.8:
                self.game_won = True
                self.game_over = True
                # 播放胜利音效
                if self.sound_manager:
                    self.sound_manager.play_success_sound()
        else:
            # 移除尾部
            self.snake.pop()
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.restart_button.handle_event(event):
                self.new_game()
                return None
            elif self.back_button.handle_event(event):
                return "back_to_menu"
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.new_game()
            elif event.key == pygame.K_ESCAPE:
                return "back_to_menu"
            elif event.key == pygame.K_h:
                # 切换控制提示
                self.show_controls = not self.show_controls
                self.controls_alpha = 255 if self.show_controls else 0
            
            if not self.game_over:
                # 方向控制
                if event.key in [pygame.K_w, pygame.K_UP]:
                    if self.direction != (0, 1):  # 不能反向
                        self.next_direction = (0, -1)
                elif event.key in [pygame.K_s, pygame.K_DOWN]:
                    if self.direction != (0, -1):
                        self.next_direction = (0, 1)
                elif event.key in [pygame.K_a, pygame.K_LEFT]:
                    if self.direction != (1, 0):
                        self.next_direction = (-1, 0)
                elif event.key in [pygame.K_d, pygame.K_RIGHT]:
                    if self.direction != (-1, 0):
                        self.next_direction = (1, 0)
        
        # 更新按钮
        self.restart_button.handle_event(event)
        self.back_button.handle_event(event)
        
        return None
    
    def draw(self, dt):
        """绘制游戏"""
        # 渐变背景
        draw_gradient_background(self.screen, self.colors['bg'], (45, 55, 75))
        
        # 游戏标题
        draw_text_with_shadow(self.screen, "Snake Game", 
                             self.screen_width // 2, 40, self.font_large, self.colors['text'])
        
        # 得分显示
        score_text = f"Score: {self.score}  |  Length: {len(self.snake)}  |  Speed: {int(1000/self.move_delay)}"
        draw_text_with_shadow(self.screen, score_text, 
                             self.screen_width // 2, 70, self.font_medium, self.colors['score'])
        
        # 绘制游戏区域
        self.draw_game_area()
        
        # 绘制按钮
        self.restart_button.draw(self.screen)
        self.back_button.draw(self.screen)
        
        # 绘制控制提示
        if self.show_controls and self.controls_alpha > 0:
            self.draw_controls_help()
        
        # 绘制游戏结束信息
        if self.game_over:
            self.draw_game_over()
    
    def draw_game_area(self):
        """绘制游戏区域"""
        # 游戏区域背景
        game_panel = ModernPanel(self.game_x - 10, self.game_y - 10,
                                self.game_area_width + 20, self.game_area_height + 20,
                                self.colors['game_bg'], self.colors['border'])
        game_panel.draw(self.screen)
        
        # 绘制网格线（可选）
        for x in range(0, self.game_area_width + 1, self.grid_size):
            pygame.draw.line(self.screen, (40, 50, 70),
                           (self.game_x + x, self.game_y),
                           (self.game_x + x, self.game_y + self.game_area_height), 1)
        
        for y in range(0, self.game_area_height + 1, self.grid_size):
            pygame.draw.line(self.screen, (40, 50, 70),
                           (self.game_x, self.game_y + y),
                           (self.game_x + self.game_area_width, self.game_y + y), 1)
        
        # 绘制食物（带脉冲效果）
        food_x = self.game_x + self.food[0] * self.grid_size
        food_y = self.game_y + self.food[1] * self.grid_size
        
        pulse_size = int(2 + math.sin(self.food_pulse) * 2)
        food_rect = pygame.Rect(food_x + pulse_size, food_y + pulse_size,
                               self.grid_size - pulse_size * 2, self.grid_size - pulse_size * 2)
        
        pygame.draw.rect(self.screen, self.colors['food'], food_rect)
        pygame.draw.rect(self.screen, (255, 150, 150), food_rect, 2)
        
        # 绘制蛇
        for i, (x, y) in enumerate(self.snake):
            rect_x = self.game_x + x * self.grid_size + 1
            rect_y = self.game_y + y * self.grid_size + 1
            rect = pygame.Rect(rect_x, rect_y, self.grid_size - 2, self.grid_size - 2)
            
            if i == 0:  # 蛇头
                pygame.draw.rect(self.screen, self.colors['snake_head'], rect)
                pygame.draw.rect(self.screen, (200, 255, 200), rect, 2)
                
                # 绘制眼睛
                eye_size = 3
                if self.direction == (1, 0):  # 向右
                    eye1_pos = (rect_x + 12, rect_y + 6)
                    eye2_pos = (rect_x + 12, rect_y + 12)
                elif self.direction == (-1, 0):  # 向左
                    eye1_pos = (rect_x + 6, rect_y + 6)
                    eye2_pos = (rect_x + 6, rect_y + 12)
                elif self.direction == (0, -1):  # 向上
                    eye1_pos = (rect_x + 6, rect_y + 6)
                    eye2_pos = (rect_x + 12, rect_y + 6)
                else:  # 向下
                    eye1_pos = (rect_x + 6, rect_y + 12)
                    eye2_pos = (rect_x + 12, rect_y + 12)
                
                pygame.draw.circle(self.screen, (0, 0, 0), eye1_pos, eye_size)
                pygame.draw.circle(self.screen, (0, 0, 0), eye2_pos, eye_size)
            else:  # 蛇身
                # 渐变效果
                alpha = max(100, 255 - i * 10)
                color = (*self.colors['snake'], min(255, alpha))
                pygame.draw.rect(self.screen, self.colors['snake'], rect)
                pygame.draw.rect(self.screen, (150, 255, 150), rect, 1)
    
    def draw_controls_help(self):
        """绘制控制提示"""
        panel_width = 250
        panel_height = 150
        panel_x = self.screen_width - panel_width - 20
        panel_y = self.game_y + 50
        
        # 创建半透明面板
        panel_surface = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        panel_alpha = int(self.controls_alpha * 0.8)
        panel_surface.fill((30, 40, 60, panel_alpha))
        
        pygame.draw.rect(panel_surface, (100, 120, 160, panel_alpha),
                        (0, 0, panel_width, panel_height), 2)
        
        self.screen.blit(panel_surface, (panel_x, panel_y))
        
        # 控制说明
        controls_text = [
            "Keyboard Controls:",
            "WASD / Arrow Keys - Move",
            "R - Restart Game",
            "H - Show/Hide Help",
            "ESC - Return to Menu"
        ]
        
        for i, text in enumerate(controls_text):
            y_offset = panel_y + 15 + i * 25
            color = (255, 255, 255, int(self.controls_alpha))
            
            if i == 0:  # 标题
                font = self.font_medium
                color = (255, 200, 100, int(self.controls_alpha))
            else:
                font = self.font_small
            
            text_surface = font.render(text, True, color[:3])
            text_surface.set_alpha(int(self.controls_alpha))
            
            text_rect = text_surface.get_rect()
            text_rect.x = panel_x + 10
            text_rect.y = y_offset
            
            self.screen.blit(text_surface, text_rect)
    
    def draw_game_over(self):
        """绘制游戏结束界面"""
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        if self.game_won:
            message = "Congratulations! You Win!"
            color = (100, 255, 100)
        else:
            message = "Game Over!"
            color = (255, 100, 100)
        
        # 绘制消息
        draw_text_with_shadow(self.screen, message,
                             self.screen_width // 2, self.screen_height // 2 - 50,
                             self.font_large, color)
        
        # 最终得分
        final_score_text = f"Final Score: {self.score}"
        draw_text_with_shadow(self.screen, final_score_text,
                             self.screen_width // 2, self.screen_height // 2 - 10,
                             self.font_medium, self.colors['score'])
        
        # 蛇的长度
        length_text = f"Snake Length: {len(self.snake)}"
        draw_text_with_shadow(self.screen, length_text,
                             self.screen_width // 2, self.screen_height // 2 + 20,
                             self.font_medium, self.colors['text'])
        
        draw_text_with_shadow(self.screen, "Press 'R' to restart or 'ESC' to return",
                             self.screen_width // 2, self.screen_height // 2 + 60,
                             self.font_small, (200, 200, 200))
