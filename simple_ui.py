import pygame
import math
from config import SCREEN_WIDTH, SCREEN_HEIGHT, mikucolor

class ModernButton:
    """现代简洁风格按钮"""
    
    def __init__(self, x, y, width, height, text, color=(70, 130, 180), text_color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.base_color = color
        self.text_color = text_color
        self.hover_color = (min(255, color[0] + 30), min(255, color[1] + 30), min(255, color[2] + 30))
        self.pressed_color = (max(0, color[0] - 20), max(0, color[1] - 20), max(0, color[2] - 20))
        self.is_hovered = False
        self.is_pressed = False
        self.animation_scale = 1.0
        
        # 字体设置
        self.font = pygame.font.Font(None, 28)
        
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
        target_scale = 1.05 if self.is_hovered else 1.0
        if self.is_pressed:
            target_scale = 0.95
            
        # 平滑动画
        self.animation_scale += (target_scale - self.animation_scale) * dt * 8
    
    def draw(self, screen):
        # 计算动画后的矩形
        center = self.rect.center
        animated_width = int(self.rect.width * self.animation_scale)
        animated_height = int(self.rect.height * self.animation_scale)
        animated_rect = pygame.Rect(0, 0, animated_width, animated_height)
        animated_rect.center = center
        
        # 阴影效果
        shadow_rect = animated_rect.copy()
        shadow_rect.x += 2
        shadow_rect.y += 2
        pygame.draw.rect(screen, (0, 0, 0, 50), shadow_rect, border_radius=8)
        
        # 选择颜色
        if self.is_pressed:
            color = self.pressed_color
        elif self.is_hovered:
            color = self.hover_color
        else:
            color = self.base_color
        
        # 绘制按钮
        pygame.draw.rect(screen, color, animated_rect, border_radius=8)
        pygame.draw.rect(screen, (255, 255, 255, 100), animated_rect, 2, border_radius=8)
        
        # 绘制文字
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=animated_rect.center)
        screen.blit(text_surface, text_rect)

class ModernPanel:
    """现代简洁风格面板"""
    
    def __init__(self, x, y, width, height, color=(40, 40, 60), border_color=(100, 100, 120)):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.border_color = border_color
        
    def draw(self, screen):
        # 绘制阴影
        shadow_rect = self.rect.copy()
        shadow_rect.x += 3
        shadow_rect.y += 3
        shadow_surface = pygame.Surface((self.rect.width, self.rect.height))
        shadow_surface.set_alpha(30)
        shadow_surface.fill((0, 0, 0))
        screen.blit(shadow_surface, shadow_rect)
        
        # 绘制面板
        pygame.draw.rect(screen, self.color, self.rect, border_radius=12)
        pygame.draw.rect(screen, self.border_color, self.rect, 2, border_radius=12)

class ProgressBar:
    """进度条"""
    
    def __init__(self, x, y, width, height, max_value=100):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_value = max_value
        self.current_value = 0
        self.target_value = 0
        self.animation_speed = 100
        
    def set_value(self, value):
        self.target_value = max(0, min(self.max_value, value))
    
    def update(self, dt):
        if self.current_value < self.target_value:
            self.current_value = min(self.target_value, 
                                   self.current_value + self.animation_speed * dt)
        elif self.current_value > self.target_value:
            self.current_value = max(self.target_value,
                                   self.current_value - self.animation_speed * dt)
    
    def draw(self, screen):
        # 背景
        pygame.draw.rect(screen, (60, 60, 80), self.rect, border_radius=self.rect.height//2)
        
        # 填充
        if self.current_value > 0:
            fill_width = int((self.current_value / self.max_value) * self.rect.width)
            fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
            pygame.draw.rect(screen, (100, 200, 255), fill_rect, border_radius=self.rect.height//2)
        
        # 边框
        pygame.draw.rect(screen, (120, 120, 140), self.rect, 2, border_radius=self.rect.height//2)

class SimpleParticle:
    """简单粒子效果"""
    
    def __init__(self, x, y, color=(255, 255, 255)):
        self.x = x
        self.y = y
        self.vx = (pygame.math.Vector2(1, 0).rotate(pygame.time.get_ticks() * 0.1)).x * 30
        self.vy = (pygame.math.Vector2(1, 0).rotate(pygame.time.get_ticks() * 0.1)).y * 30
        self.color = color
        self.alpha = 255
        self.size = 2
        
    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.alpha = max(0, self.alpha - 200 * dt)
        return self.alpha > 0
    
    def draw(self, screen):
        if self.alpha > 0:
            color = (*self.color, int(self.alpha))
            temp_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp_surface, color, (self.size, self.size), self.size)
            screen.blit(temp_surface, (self.x - self.size, self.y - self.size))

def draw_gradient_background(screen, top_color, bottom_color):
    """绘制渐变背景"""
    for i in range(SCREEN_HEIGHT):
        ratio = i / SCREEN_HEIGHT
        r = int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio)
        g = int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio)
        b = int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
        pygame.draw.line(screen, (r, g, b), (0, i), (SCREEN_WIDTH, i))

def draw_text_with_shadow(screen, text, x, y, font, color=(255, 255, 255), shadow_color=(0, 0, 0)):
    """绘制带阴影的文字"""
    # 绘制阴影
    shadow_surface = font.render(text, True, shadow_color)
    shadow_rect = shadow_surface.get_rect(center=(x + 2, y + 2))
    screen.blit(shadow_surface, shadow_rect)
    
    # 绘制主文字
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, text_rect)
