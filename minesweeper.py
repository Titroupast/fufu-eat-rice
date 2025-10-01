import pygame
import random
import math
from simple_ui import ModernButton, ModernPanel, draw_gradient_background, draw_text_with_shadow

class ModernMinesweeper:
    def __init__(self, screen, sound_manager=None):
        """初始化现代化扫雷游戏"""
        self.screen = screen
        self.sound_manager = sound_manager
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        
        # 游戏设置
        self.grid_width = 20
        self.grid_height = 15
        self.num_mines = 40
        self.cell_size = 28
        
        # 计算游戏区域位置（居中）
        self.board_width = self.grid_width * self.cell_size
        self.board_height = self.grid_height * self.cell_size
        self.board_x = (self.screen_width - self.board_width) // 2
        self.board_y = 80  # 留出顶部空间给UI
        
        # 字体
        self.font_cell = pygame.font.Font(None, 20)
        self.font_ui = pygame.font.Font(None, 32)
        self.font_large = pygame.font.Font(None, 48)
        
        # 颜色方案
        self.colors = {
            'bg': (45, 55, 75),
            'hidden': (80, 100, 140),
            'revealed': (220, 230, 250),
            'mine': (200, 50, 50),
            'flag': (255, 100, 100),
            'cursor': (255, 200, 100),
            'border': (100, 120, 160),
            'hover': (120, 140, 180),
            'pressed': (60, 80, 120)
        }
        
        # 数字颜色
        self.number_colors = {
            1: (50, 100, 255), 2: (50, 180, 50), 3: (255, 50, 50), 4: (100, 50, 255),
            5: (180, 50, 50), 6: (50, 180, 180), 7: (50, 50, 50), 8: (150, 150, 150)
        }
        
        # UI按钮
        self.new_game_button = ModernButton(50, 20, 120, 40, "New Game", (70, 130, 180))
        self.back_button = ModernButton(self.screen_width - 120, 20, 80, 40, "Back", (120, 120, 120))
        
        # 游戏状态
        self.cursor_x = self.grid_width // 2
        self.cursor_y = self.grid_height // 2
        self.mouse_hover_x = -1
        self.mouse_hover_y = -1
        
        # 双击检测
        self.last_click_time = 0
        self.last_click_pos = (-1, -1)
        self.double_click_threshold = 300  # 毫秒
        
        # 键盘连续移动支持
        self.keys_pressed = set()
        self.key_repeat_delay = 150  # 初始延迟（毫秒）
        self.key_repeat_interval = 50  # 重复间隔（毫秒）
        self.last_key_times = {}
        
        # 控制提示显示
        self.show_controls = False
        self.controls_alpha = 0
        
        # 动画效果
        self.reveal_animations = []
        self.explosion_particles = []
        self.flag_animations = []
        
        self.new_game()
    
    def new_game(self):
        """开始新游戏"""
        self.grid = [[{
            'is_mine': False, 'is_revealed': False, 'is_flagged': False,
            'adjacent_mines': 0, 'animation_progress': 0, 'reveal_time': 0
        } for _ in range(self.grid_width)] for _ in range(self.grid_height)]
        
        self.game_over = False
        self.game_won = False
        self.first_click = True
        self.start_time = pygame.time.get_ticks()
        self.reveal_animations.clear()
        self.explosion_particles.clear()
        self.flag_animations.clear()
        
        # 重置光标位置
        self.cursor_x = self.grid_width // 2
        self.cursor_y = self.grid_height // 2
        
        # 重置双击状态
        self.last_click_time = 0
        self.last_click_pos = (-1, -1)
        
        # 重置键盘状态
        self.keys_pressed.clear()
        self.last_key_times.clear()
    
    def place_mines(self, safe_x, safe_y):
        """放置地雷，确保第一次点击安全"""
        mine_positions = set()
        while len(mine_positions) < self.num_mines:
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)
            # 确保安全区域
            if abs(x - safe_x) <= 1 and abs(y - safe_y) <= 1:
                continue
            if (x, y) not in mine_positions:
                mine_positions.add((x, y))
                self.grid[y][x]['is_mine'] = True
        
        self.calculate_adjacent_mines()
    
    def calculate_adjacent_mines(self):
        """计算每个格子周围的地雷数量"""
        for y in range(self.grid_height):
            for x in range(self.grid_width):
                if self.grid[y][x]['is_mine']:
                    continue
                count = 0
                for dy in [-1, 0, 1]:
                    for dx in [-1, 0, 1]:
                        if dy == 0 and dx == 0:
                            continue
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < self.grid_width and 0 <= ny < self.grid_height 
                            and self.grid[ny][nx]['is_mine']):
                            count += 1
                self.grid[y][x]['adjacent_mines'] = count
    
    def reveal_cell(self, x, y):
        """揭开格子"""
        if self.first_click:
            self.place_mines(x, y)
            self.first_click = False
        
        if not (0 <= x < self.grid_width and 0 <= y < self.grid_height):
            return
        
        cell = self.grid[y][x]
        if cell['is_revealed'] or cell['is_flagged']:
            return
        
        cell['is_revealed'] = True
        cell['reveal_time'] = pygame.time.get_ticks()
        
        # 播放揭开音效
        if self.sound_manager:
            self.sound_manager.play_move_sound()
        
        # 添加揭开动画
        self.reveal_animations.append({
            'x': x, 'y': y, 'start_time': pygame.time.get_ticks(), 'duration': 300
        })
        
        if cell['is_mine']:
            self.game_over = True
            self.game_won = False
            # 播放爆炸音效
            if self.sound_manager:
                self.sound_manager.play_crash_sound()
            # 添加爆炸粒子效果
            self.create_explosion(x, y)
            return
        
        # 如果是空格子，递归揭开周围
        if cell['adjacent_mines'] == 0:
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    if dy == 0 and dx == 0:
                        continue
                    self.reveal_cell(x + dx, y + dy)
        
        self.check_win_condition()
    
    def toggle_flag(self, x, y):
        """切换旗帜"""
        if not (0 <= x < self.grid_width and 0 <= y < self.grid_height):
            return
        
        # 游戏结束后不能插旗
        if self.game_over:
            return
        
        cell = self.grid[y][x]
        if not cell['is_revealed']:
            cell['is_flagged'] = not cell['is_flagged']
            # 播放标记音效
            if self.sound_manager:
                self.sound_manager.play_eat_sound()
            # 添加旗帜动画
            self.flag_animations.append({
                'x': x, 'y': y, 'start_time': pygame.time.get_ticks(), 
                'duration': 200, 'is_flag': cell['is_flagged']
            })
            # 检查胜利条件（每次插旗后都检查）
            self.check_win_condition()
    
    def check_win_condition(self):
        """检查胜利条件"""
        # 方法1: 所有安全格子都被揭开
        revealed_count = sum(1 for row in self.grid for cell in row 
                           if cell['is_revealed'] and not cell['is_mine'])
        total_safe_cells = self.grid_width * self.grid_height - self.num_mines
        
        # 方法2: 所有地雷都被正确标记，且没有错误标记
        flagged_mines = sum(1 for row in self.grid for cell in row 
                          if cell['is_flagged'] and cell['is_mine'])
        wrong_flags = sum(1 for row in self.grid for cell in row 
                        if cell['is_flagged'] and not cell['is_mine'])
        
        # 胜利条件：所有安全格子都揭开 或者 所有地雷都正确标记且无错误标记
        if (revealed_count == total_safe_cells or 
            (flagged_mines == self.num_mines and wrong_flags == 0)):
            self.game_over = True
            self.game_won = True
            # 播放胜利音效
            if self.sound_manager:
                self.sound_manager.play_success_sound()
    
    def create_explosion(self, x, y):
        """创建爆炸粒子效果"""
        center_x = self.board_x + x * self.cell_size + self.cell_size // 2
        center_y = self.board_y + y * self.cell_size + self.cell_size // 2
        
        for _ in range(20):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 150)
            self.explosion_particles.append({
                'x': center_x,
                'y': center_y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'life': 1.0,
                'color': (255, random.randint(50, 150), 0)
            })
    
    def update(self, dt):
        """更新游戏状态"""
        # 更新按钮
        self.new_game_button.update(dt)
        self.back_button.update(dt)
        
        # 处理连续按键移动
        self.handle_continuous_keys()
        
        # 更新爆炸粒子
        for particle in self.explosion_particles[:]:
            particle['x'] += particle['vx'] * dt
            particle['y'] += particle['vy'] * dt
            particle['life'] -= dt * 2
            if particle['life'] <= 0:
                self.explosion_particles.remove(particle)
        
        # 更新旗帜动画
        current_time = pygame.time.get_ticks()
        self.flag_animations = [anim for anim in self.flag_animations 
                               if current_time - anim['start_time'] < anim['duration']]
        
        # 更新鼠标悬停
        mouse_pos = pygame.mouse.get_pos()
        grid_x = (mouse_pos[0] - self.board_x) // self.cell_size
        grid_y = (mouse_pos[1] - self.board_y) // self.cell_size
        
        if (0 <= grid_x < self.grid_width and 0 <= grid_y < self.grid_height and
            self.board_y <= mouse_pos[1] <= self.board_y + self.board_height):
            self.mouse_hover_x = grid_x
            self.mouse_hover_y = grid_y
        else:
            self.mouse_hover_x = -1
            self.mouse_hover_y = -1
            
        # 控制提示渐隐效果
        if self.show_controls and not self.first_click and self.controls_alpha > 0:
            self.controls_alpha = max(0, self.controls_alpha - dt * 100)
    
    def handle_continuous_keys(self):
        """处理连续按键"""
        if self.game_over:
            return
            
        current_time = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        
        # 检查方向键
        movement_keys = {
            pygame.K_w: (0, -1),
            pygame.K_UP: (0, -1),
            pygame.K_s: (0, 1),
            pygame.K_DOWN: (0, 1),
            pygame.K_a: (-1, 0),
            pygame.K_LEFT: (-1, 0),
            pygame.K_d: (1, 0),
            pygame.K_RIGHT: (1, 0)
        }
        
        for key, (dx, dy) in movement_keys.items():
            if keys[key]:
                # 检查是否应该移动
                should_move = False
                if key not in self.last_key_times:
                    # 首次按下
                    should_move = True
                    self.last_key_times[key] = current_time
                else:
                    # 检查重复间隔
                    time_since_last = current_time - self.last_key_times[key]
                    if time_since_last >= self.key_repeat_interval:
                        should_move = True
                        self.last_key_times[key] = current_time
                
                if should_move:
                    new_x = max(0, min(self.grid_width - 1, self.cursor_x + dx))
                    new_y = max(0, min(self.grid_height - 1, self.cursor_y + dy))
                    self.cursor_x = new_x
                    self.cursor_y = new_y
            else:
                # 按键释放，清除时间记录
                if key in self.last_key_times:
                    del self.last_key_times[key]
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.new_game_button.handle_event(event):
                self.new_game()
                return None
            elif self.back_button.handle_event(event):
                return "back_to_menu"
            
            if not self.game_over:
                mouse_pos = pygame.mouse.get_pos()
                grid_x = (mouse_pos[0] - self.board_x) // self.cell_size
                grid_y = (mouse_pos[1] - self.board_y) // self.cell_size
                
                if (0 <= grid_x < self.grid_width and 0 <= grid_y < self.grid_height):
                    self.cursor_x, self.cursor_y = grid_x, grid_y
                    current_time = pygame.time.get_ticks()
                    
                    if event.button == 1:  # 左键
                        # 检测双击
                        is_double_click = (
                            current_time - self.last_click_time < self.double_click_threshold and
                            self.last_click_pos == (grid_x, grid_y)
                        )
                        
                        if is_double_click:
                            # 双击：如果有旗帜先取消，然后揭开
                            cell = self.grid[grid_y][grid_x]
                            if cell['is_flagged']:
                                self.toggle_flag(grid_x, grid_y)
                            self.reveal_cell(grid_x, grid_y)
                        else:
                            # 单击：正常揭开
                            self.reveal_cell(grid_x, grid_y)
                        
                        self.last_click_time = current_time
                        self.last_click_pos = (grid_x, grid_y)
                        
                    elif event.button == 3:  # 右键
                        self.toggle_flag(grid_x, grid_y)
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.new_game()
            elif event.key == pygame.K_ESCAPE:
                return "back_to_menu"
            elif event.key == pygame.K_h:
                # 切换控制提示显示
                self.show_controls = not self.show_controls
                self.controls_alpha = 255 if self.show_controls else 0
            
            if not self.game_over:
                if event.key == pygame.K_SPACE:
                    # 如果格子有旗帜，先取消旗帜再揭开
                    cell = self.grid[self.cursor_y][self.cursor_x]
                    if cell['is_flagged']:
                        self.toggle_flag(self.cursor_x, self.cursor_y)
                    self.reveal_cell(self.cursor_x, self.cursor_y)
                elif event.key == pygame.K_f:
                    self.toggle_flag(self.cursor_x, self.cursor_y)
        
        # 更新按钮
        self.new_game_button.handle_event(event)
        self.back_button.handle_event(event)
        
        return None
    
    def draw(self, dt):
        """绘制游戏"""
        # 渐变背景
        draw_gradient_background(self.screen, self.colors['bg'], (30, 40, 60))
        
        # 绘制标题
        draw_text_with_shadow(self.screen, "Modern Minesweeper", 
                             self.screen_width // 2, 40, self.font_large, (255, 255, 255))
        
        # 绘制游戏信息
        flags_used = sum(1 for row in self.grid for cell in row if cell['is_flagged'])
        mines_left = self.num_mines - flags_used
        
        info_text = f"Mines: {mines_left}  |  Size: {self.grid_width}x{self.grid_height}"
        if not self.first_click and not self.game_over:
            elapsed_time = (pygame.time.get_ticks() - self.start_time) // 1000
            info_text += f"  |  Time: {elapsed_time}s"
        
        draw_text_with_shadow(self.screen, info_text, 
                             self.screen_width // 2, self.board_y - 20, 
                             self.font_ui, (200, 220, 255))
        
        # 绘制游戏板
        self.draw_board()
        
        # 绘制按钮
        self.new_game_button.draw(self.screen)
        self.back_button.draw(self.screen)
        
        # 绘制粒子效果
        self.draw_particles()
        
        # 绘制控制提示
        if self.show_controls and self.controls_alpha > 0:
            self.draw_controls_help()
        
        # 绘制游戏结束信息
        if self.game_over:
            self.draw_game_over()
    
    def draw_board(self):
        """绘制游戏板"""
        # 绘制背景面板
        board_panel = ModernPanel(self.board_x - 10, self.board_y - 10, 
                                 self.board_width + 20, self.board_height + 20,
                                 (60, 70, 90), (100, 120, 160))
        board_panel.draw(self.screen)
        
        # 绘制格子
        for y in range(self.grid_height):
            for x in range(self.grid_width):
                self.draw_cell(x, y)
    
    def draw_cell(self, x, y):
        """绘制单个格子"""
        rect = pygame.Rect(self.board_x + x * self.cell_size, 
                          self.board_y + y * self.cell_size,
                          self.cell_size, self.cell_size)
        
        cell = self.grid[y][x]
        
        # 确定格子颜色
        if cell['is_revealed']:
            if cell['is_mine']:
                color = self.colors['mine']
            else:
                color = self.colors['revealed']
        else:
            color = self.colors['hidden']
            # 鼠标悬停效果
            if x == self.mouse_hover_x and y == self.mouse_hover_y:
                color = self.colors['hover']
        
        # 绘制格子背景
        pygame.draw.rect(self.screen, color, rect)
        
        # 绘制3D边框效果
        if not cell['is_revealed']:
            # 高光
            pygame.draw.line(self.screen, (255, 255, 255, 100), 
                           (rect.left, rect.top), (rect.right-1, rect.top), 1)
            pygame.draw.line(self.screen, (255, 255, 255, 100), 
                           (rect.left, rect.top), (rect.left, rect.bottom-1), 1)
            # 阴影
            pygame.draw.line(self.screen, (0, 0, 0, 100), 
                           (rect.left+1, rect.bottom-1), (rect.right-1, rect.bottom-1), 1)
            pygame.draw.line(self.screen, (0, 0, 0, 100), 
                           (rect.right-1, rect.top+1), (rect.right-1, rect.bottom-1), 1)
        
        # 绘制内容
        if cell['is_revealed']:
            if cell['is_mine']:
                # 绘制地雷
                pygame.draw.circle(self.screen, (0, 0, 0), rect.center, 8)
                pygame.draw.circle(self.screen, (255, 255, 255), 
                                 (rect.center[0] - 3, rect.center[1] - 3), 2)
            elif cell['adjacent_mines'] > 0:
                # 绘制数字
                color = self.number_colors.get(cell['adjacent_mines'], (0, 0, 0))
                text = self.font_cell.render(str(cell['adjacent_mines']), True, color)
                text_rect = text.get_rect(center=rect.center)
                self.screen.blit(text, text_rect)
        elif cell['is_flagged']:
            # 绘制旗帜（带动画效果）
            flag_scale = 1.0
            current_time = pygame.time.get_ticks()
            
            # 检查是否有旗帜动画
            for anim in self.flag_animations:
                if anim['x'] == x and anim['y'] == y:
                    progress = (current_time - anim['start_time']) / anim['duration']
                    if progress <= 1.0:
                        if anim['is_flag']:  # 添加旗帜
                            flag_scale = min(1.0, progress * 2)
                        else:  # 移除旗帜
                            flag_scale = max(0.0, 1.0 - progress * 2)
                    break
            
            if flag_scale > 0:
                flag_color = self.colors['flag']
                size = int(6 * flag_scale)
                pygame.draw.polygon(self.screen, flag_color, [
                    (rect.centerx - size, rect.centery - size),
                    (rect.centerx + int(4*flag_scale), rect.centery - int(3*flag_scale)),
                    (rect.centerx - size, rect.centery)
                ])
                pygame.draw.line(self.screen, (100, 50, 0), 
                               (rect.centerx - size, rect.centery - size),
                               (rect.centerx - size, rect.centery + 6), 2)
        
        # 绘制光标
        if x == self.cursor_x and y == self.cursor_y:
            pygame.draw.rect(self.screen, self.colors['cursor'], rect, 3)
        
        # 绘制边框
        pygame.draw.rect(self.screen, self.colors['border'], rect, 1)
    
    def draw_particles(self):
        """绘制粒子效果"""
        for particle in self.explosion_particles:
            if particle['life'] > 0:
                alpha = int(255 * particle['life'])
                color = (*particle['color'], alpha)
                size = max(1, int(4 * particle['life']))
                
                temp_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(temp_surface, color, (size, size), size)
                self.screen.blit(temp_surface, 
                               (particle['x'] - size, particle['y'] - size))
    
    def draw_controls_help(self):
        """绘制控制提示"""
        # 计算控制面板位置
        panel_width = 280
        panel_height = 180
        panel_x = self.screen_width - panel_width - 20
        panel_y = self.board_y + self.board_height - panel_height - 10
        
        # 创建半透明面板
        panel_surface = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        panel_alpha = int(self.controls_alpha * 0.8)
        panel_surface.fill((30, 40, 60, panel_alpha))
        
        # 绘制面板边框
        pygame.draw.rect(panel_surface, (100, 120, 160, panel_alpha), 
                        (0, 0, panel_width, panel_height), 2)
        
        self.screen.blit(panel_surface, (panel_x, panel_y))
        
        # 控制说明文本
        controls_text = [
            "keyboard controls:",
            "WASD / move",
            "space - reveal",
            "F - flag/cancel flag",
            "R - restart game",
            "H - show/hide help",
            "ESC - return to main menu"
        ]
        
        # 绘制文本
        for i, text in enumerate(controls_text):
            y_offset = panel_y + 15 + i * 22
            color = (255, 255, 255, int(self.controls_alpha))
            
            if i == 0:  # 标题
                font = self.font_ui
                color = (255, 200, 100, int(self.controls_alpha))
            else:
                font = pygame.font.Font(None, 24)
            
            # 创建带透明度的文字表面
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
            # 显示所有地雷
            for row in self.grid:
                for cell in row:
                    if cell['is_mine']:
                        cell['is_revealed'] = True
        
        # 绘制消息
        draw_text_with_shadow(self.screen, message, 
                             self.screen_width // 2, self.screen_height // 2 - 30,
                             self.font_large, color)
        
        draw_text_with_shadow(self.screen, "Press 'R' to restart or 'ESC' to return", 
                             self.screen_width // 2, self.screen_height // 2 + 20,
                             self.font_ui, (255, 255, 255))
