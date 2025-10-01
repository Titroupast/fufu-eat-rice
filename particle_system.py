import pygame
import random
import math

class Particle:
    def __init__(self, x, y, vx, vy, color, life, size=3):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.life = life
        self.max_life = life
        self.size = size
        self.gravity = 0.1
        
    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt
        self.life -= dt
        
        # 随着生命值减少，粒子变小变透明
        life_ratio = self.life / self.max_life
        self.size = max(1, int(3 * life_ratio))
        
        return self.life > 0
    
    def draw(self, screen):
        if self.life > 0:
            life_ratio = self.life / self.max_life
            alpha = int(255 * life_ratio)
            color = (*self.color[:3], alpha)
            
            # 创建临时surface来支持alpha
            temp_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp_surface, color, (self.size, self.size), self.size)
            screen.blit(temp_surface, (self.x - self.size, self.y - self.size))

class ParticleSystem:
    def __init__(self):
        self.particles = []
        
    def add_star_collect_effect(self, x, y):
        """添加收集星星的粒子效果"""
        colors = [(255, 255, 0), (255, 200, 0), (255, 150, 0)]  # 黄色系
        for _ in range(15):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 150)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = random.choice(colors)
            life = random.uniform(0.5, 1.5)
            size = random.randint(2, 4)
            self.particles.append(Particle(x, y, vx, vy, color, life, size))
    
    def add_level_complete_effect(self, x, y):
        """添加关卡完成的粒子效果"""
        colors = [(0, 255, 0), (0, 200, 100), (100, 255, 100)]  # 绿色系
        for _ in range(25):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(80, 200)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed - random.uniform(50, 100)  # 向上喷射
            color = random.choice(colors)
            life = random.uniform(1.0, 2.0)
            size = random.randint(3, 6)
            self.particles.append(Particle(x, y, vx, vy, color, life, size))
    
    def add_crash_effect(self, x, y):
        """添加撞墙的粒子效果"""
        colors = [(255, 0, 0), (255, 100, 0), (200, 0, 0)]  # 红色系
        for _ in range(10):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(30, 100)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = random.choice(colors)
            life = random.uniform(0.3, 0.8)
            size = random.randint(2, 3)
            self.particles.append(Particle(x, y, vx, vy, color, life, size))
    
    def add_player_trail(self, x, y):
        """添加玩家移动轨迹效果"""
        if random.random() < 0.3:  # 30%概率生成轨迹粒子
            colors = [(100, 150, 255), (150, 200, 255)]  # 蓝色系
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(10, 30)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = random.choice(colors)
            life = random.uniform(0.2, 0.5)
            size = random.randint(1, 2)
            self.particles.append(Particle(x, y, vx, vy, color, life, size))
    
    def update(self, dt):
        """更新所有粒子"""
        self.particles = [p for p in self.particles if p.update(dt)]
    
    def draw(self, screen):
        """绘制所有粒子"""
        for particle in self.particles:
            particle.draw(screen)
    
    def clear(self):
        """清除所有粒子"""
        self.particles.clear()
