import pygame
import os

from player import Player
from wall import Wall
from star import Star
from target import Target
from collided import collided_cric
from particle_system import ParticleSystem
from sound_manager import SoundManager

class GameManager:
    def __init__(self,screen,level=1):
        self.screen=screen
        self.level=level
        self.player=None
        self.walls=pygame.sprite.Group()
        self.stars=pygame.sprite.Group()
        self.stars_cnt=0
        self.targets=pygame.sprite.Group()
        self.targets_cnt=0
        self.sound_manager = SoundManager()
        self.particle_system = ParticleSystem()
        self.load()

    def load_walls(self,walls):
        self.walls.empty()#清空
        for x,y,width,height in walls:
            wall=Wall(x,y,width,height)
            wall.add(self.walls)

    def load_stars(self,stars):
        self.stars.empty()
        for x,y in stars:
            star=Star(x,y)
            star.add(self.stars)

    def load_target(self,targets):
        self.targets.empty()
        for x,y in targets:
            targets=Target(x,y)
            targets.add(self.targets)

    def load_player(self,cenrt_x,cenrt_y):
        if self.player:
            self.player.kill()
        self.player=Player(cenrt_x,cenrt_y, self.sound_manager)

    def load(self):#加载地图信息
        with open("static/maps/level%d.txt"%self.level,'r') as fin:
            walls_cnt=int(fin.readline())
            walls=[]
            for i in range(walls_cnt):
                x,y,width,height=map(int ,fin.readline().split())
                walls.append((x,y,width,height))
            self.load_walls(walls)
            self.stars_cnt=int(fin.readline())
            stars=[]
            for i in range(self.stars_cnt):
                x,y=map(int ,fin.readline().split())
                stars.append((x,y))
            self.load_stars(stars)
            self.targets_cnt=int(fin.readline())
            targets=[]
            for i in range(self.targets_cnt):
                x,y=map(int ,fin.readline().split())
                targets.append((x,y))
            self.load_target(targets)
            center_x,center_y=map(int,fin.readline().split())
            self.load_player(center_x,center_y)


    def check_collide(self):
        # 检查撞墙
        if pygame.sprite.spritecollide(self.player,self.walls,False):
            self.player.crash()
            # 添加撞墙粒子效果
            self.particle_system.add_crash_effect(
                self.player.rect.centerx, 
                self.player.rect.centery
            )
            
        # 检查收集星星
        collected_stars = pygame.sprite.spritecollide(self.player,self.stars,True,collided_cric)
        if collected_stars:
            self.sound_manager.play_eat_sound()
            self.stars_cnt-=1
            # 为每个收集到的星星添加粒子效果
            for star in collected_stars:
                self.particle_system.add_star_collect_effect(
                    star.rect.centerx, 
                    star.rect.centery
                )
                
        # 检查到达目标
        if self.stars_cnt == 0:
            if pygame.sprite.spritecollide(self.player,self.targets,True,collided_cric):
               self.sound_manager.play_success_sound()
               # 添加关卡完成粒子效果
               self.particle_system.add_level_complete_effect(
                   self.player.rect.centerx, 
                   self.player.rect.centery
               )
               self.targets_cnt-=1
               if self.targets_cnt == 0:
                  return True
        return False

    def next_level(self):
        self.level+=1
        if os.path.isfile("static/maps/level%d.txt"%self.level):
            self.load()
            return True
        return False

    def update(self, dt=1/60):
        # 更新游戏对象
        self.stars.update()
        self.targets.update()
        self.player.update()
        
        # 添加玩家移动轨迹效果
        if abs(self.player.move_v_x) > 50 or abs(self.player.move_v_y) > 50:
            self.particle_system.add_player_trail(
                self.player.rect.centerx, 
                self.player.rect.centery
            )
        
        # 更新粒子系统
        self.particle_system.update(dt)
        
        # 检查碰撞
        success = self.check_collide()
        
        # 绘制游戏对象
        self.stars.draw(self.screen)
        self.targets.draw(self.screen)
        self.screen.blit(self.player.image, self.player.rect)
        self.walls.update()
        self.walls.draw(self.screen)
        
        # 绘制粒子效果
        self.particle_system.draw(self.screen)
        
        return success
    
    def reset_level(self):
        """重置当前关卡"""
        self.particle_system.clear()
        self.load()
        
    def get_stars_remaining(self):
        """获取剩余星星数量"""
        return self.stars_cnt