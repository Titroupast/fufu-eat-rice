import pygame
import math
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, mikucolor

class GlassEffect:
    """液态玻璃效果类"""
    
    @staticmethod
    def create_glass_surface(width, height, base_color=(255, 255, 255), alpha=80):
        """创建玻璃效果的Surface"""
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # 基础半透明背景
        surface.fill((*base_color, alpha))
        
        # 添加渐变效果
        for i in range(height):
            gradient_alpha = max(20, alpha - int(i * 0.3))
            color = (*base_color, gradient_alpha)
            pygame.draw.line(surface, color, (0, i), (width, i))
        
        # 添加高光效果
        highlight_color = (255, 255, 255, 120)
        pygame.draw.line(surface, highlight_color, (5, 5), (width-5, 5), 2)
        pygame.draw.line(surface, highlight_color, (5, 5), (5, height-5), 2)
        
        # 添加边框
        border_color = (255, 255, 255, 60)
        pygame.draw.rect(surface, border_color, (0, 0, width, height), 2)
        
        return surface
    
    @staticmethod
    def create_frosted_glass(width, height, base_color=(255, 255, 255), alpha=100):
        """创建磨砂玻璃效果"""
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # 基础背景
        surface.fill((*base_color, alpha))
        
        # 添加噪点效果模拟磨砂
        for _ in range(width * height // 20):
            x = random.randint(0, width-1)
            y = random.randint(0, height-1)
            noise_alpha = random.randint(10, 50)
            noise_color = (255, 255, 255, noise_alpha)
            pygame.draw.circle(surface, noise_color, (x, y), 1)
        
        # 边框效果
        pygame.draw.rect(surface, (255, 255, 255, 80), (0, 0, width, height), 1)
        
        return surface

class GlassButton:
    """液态玻璃效果按钮"""
    
    def __init__(self, x, y, width, height, text, base_color=(100, 150, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.base_color = base_color
        self.is_hovered = False
        self.is_pressed = False
        self.animation_offset = 0
        
        # 字体设置
        try:
            self.font = pygame.font.SysFont("PingFang SC,Helvetica Neue,Arial Unicode MS", 24)
        except:
            self.font = pygame.font.Font(None, 24)
        
        # 预生成玻璃效果
        self.glass_normal = GlassEffect.create_glass_surface(width, height, base_color, 120)
        self.glass_hover = GlassEffect.create_glass_surface(width, height, 
                                                          (min(255, base_color[0] + 30),
                                                           min(255, base_color[1] + 30),
                                                           min(255, base_color[2] + 30)), 150)
        self.glass_pressed = GlassEffect.create_glass_surface(width, height, base_color, 90)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True
                return True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.is_pressed = False
        return False
    
    def update(self, dt):
        """更新动画"""
        if self.is_hovered:
            self.animation_offset = min(5, self.animation_offset + dt * 20)
        else:
            self.animation_offset = max(0, self.animation_offset - dt * 20)
    
    def draw(self, screen):
        # 阴影效果
        shadow_rect = self.rect.copy()
        shadow_rect.x += 3
        shadow_rect.y += 3
        shadow_surface = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        shadow_surface.fill((0, 0, 0, 30))
        screen.blit(shadow_surface, shadow_rect)
        
        # 选择玻璃效果
        if self.is_pressed:
            glass_surface = self.glass_pressed
            offset = 1
        elif self.is_hovered:
            glass_surface = self.glass_hover
            offset = -int(self.animation_offset)
        else:
            glass_surface = self.glass_normal
            offset = 0
        
        # 绘制按钮
        button_rect = self.rect.copy()
        button_rect.y += offset
        screen.blit(glass_surface, button_rect)
        
        # 绘制文字
        text_surface = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=button_rect.center)
        screen.blit(text_surface, text_rect)

class GlassPanel:
    """液态玻璃面板"""
    
    def __init__(self, x, y, width, height, base_color=(50, 100, 150)):
        self.rect = pygame.Rect(x, y, width, height)
        self.base_color = base_color
        self.wave_offset = 0
        
        # 创建玻璃效果
        self.glass_surface = GlassEffect.create_frosted_glass(width, height, base_color, 100)
        
        # 创建波浪效果的点
        self.wave_points = []
        for i in range(0, width, 10):
            self.wave_points.append([i, random.randint(0, height)])
    
    def update(self, dt):
        """更新波浪动画"""
        self.wave_offset += dt * 2
        
        # 更新波浪点
        for i, point in enumerate(self.wave_points):
            point[1] += math.sin(self.wave_offset + i * 0.5) * 0.5
    
    def draw(self, screen):
        # 绘制基础玻璃面板
        screen.blit(self.glass_surface, self.rect)
        
        # 绘制波浪效果
        if len(self.wave_points) > 1:
            wave_color = (255, 255, 255, 40)
            temp_surface = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            
            for i in range(len(self.wave_points) - 1):
                start_pos = (int(self.wave_points[i][0]), int(self.wave_points[i][1]))
                end_pos = (int(self.wave_points[i+1][0]), int(self.wave_points[i+1][1]))
                pygame.draw.line(temp_surface, wave_color, start_pos, end_pos, 2)
            
            screen.blit(temp_surface, self.rect)

class GlassProgressBar:
    """液态玻璃进度条"""
    
    def __init__(self, x, y, width, height, max_value=100):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_value = max_value
        self.current_value = 0
        self.target_value = 0
        self.animation_speed = 100  # 每秒增长的数值
        
        # 创建背景和填充效果
        self.bg_surface = GlassEffect.create_glass_surface(width, height, (50, 50, 50), 80)
        self.fill_surface = GlassEffect.create_glass_surface(width, height, (100, 200, 255), 150)
    
    def set_value(self, value):
        """设置目标值"""
        self.target_value = max(0, min(self.max_value, value))
    
    def update(self, dt):
        """更新动画"""
        if self.current_value < self.target_value:
            self.current_value = min(self.target_value, 
                                   self.current_value + self.animation_speed * dt)
        elif self.current_value > self.target_value:
            self.current_value = max(self.target_value,
                                   self.current_value - self.animation_speed * dt)
    
    def draw(self, screen):
        # 绘制背景
        screen.blit(self.bg_surface, self.rect)
        
        # 绘制填充
        if self.current_value > 0:
            fill_width = int((self.current_value / self.max_value) * self.rect.width)
            fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
            
            # 裁剪填充表面
            fill_surface_clipped = pygame.Surface((fill_width, self.rect.height), pygame.SRCALPHA)
            fill_surface_clipped.blit(self.fill_surface, (0, 0), (0, 0, fill_width, self.rect.height))
            screen.blit(fill_surface_clipped, fill_rect)

class ParticleField:
    """粒子场背景效果"""
    
    def __init__(self, width, height, particle_count=50):
        self.width = width
        self.height = height
        self.particles = []
        
        # 创建粒子
        for _ in range(particle_count):
            self.particles.append({
                'x': random.randint(0, width),
                'y': random.randint(0, height),
                'vx': random.uniform(-20, 20),
                'vy': random.uniform(-20, 20),
                'size': random.randint(1, 3),
                'alpha': random.randint(20, 80),
                'color': (random.randint(100, 255), random.randint(100, 255), random.randint(200, 255))
            })
    
    def update(self, dt):
        """更新粒子"""
        for particle in self.particles:
            particle['x'] += particle['vx'] * dt
            particle['y'] += particle['vy'] * dt
            
            # 边界检查
            if particle['x'] < 0 or particle['x'] > self.width:
                particle['vx'] *= -1
            if particle['y'] < 0 or particle['y'] > self.height:
                particle['vy'] *= -1
            
            # 保持在边界内
            particle['x'] = max(0, min(self.width, particle['x']))
            particle['y'] = max(0, min(self.height, particle['y']))
    
    def draw(self, screen):
        """绘制粒子场"""
        temp_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        for particle in self.particles:
            color = (*particle['color'], particle['alpha'])
            pygame.draw.circle(temp_surface, color, 
                             (int(particle['x']), int(particle['y'])), 
                             particle['size'])
        
        screen.blit(temp_surface, (0, 0))
