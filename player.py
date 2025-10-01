import pygame

from config import V,A,Ff


class Player(pygame.sprite.Sprite):
    def __init__(self,cenrt_x,cenrt_y, sound_manager=None):
        super().__init__()
        self.width=75
        self.height=75
        #self.forward_angle=0 #旋转角
        self.image_source=pygame.image.load("static/images/fufu.jpg").convert()
        self.image=pygame.transform.scale(self.image_source,(self.width,self.height))
        #self.image.fill((255,255,255))#染色
        self.rect=self.image.get_rect()
        #中心点，保证居中
        self.rect.center=(cenrt_x,cenrt_y)
        self.last_time=pygame.time.get_ticks()# 返回当前时刻(ms)
        self.delta_time=0

        self.move_v_limit=V
        self.move_v_x=0
        self.move_v_y=0
        self.move_a=A
        self.friction=Ff
        self.sound_manager = sound_manager

    def update_delta_time(self):
        cur_time=pygame.time.get_ticks()#当前帧
        self.delta_time=(cur_time-self.last_time)/1000 #change ms=>s
        self.last_time=cur_time

    def input(self):
        key_pressed = pygame.key.get_pressed()
        any_key_pressed = False
        
        if key_pressed[pygame.K_w]:
            self.move_v_y += self.delta_time * self.move_a
            self.move_v_y = min(self.move_v_y, self.move_v_limit)
            any_key_pressed = True

        if key_pressed[pygame.K_s]:
            self.move_v_y -= self.delta_time * self.move_a
            self.move_v_y = max(self.move_v_y, -self.move_v_limit)
            any_key_pressed = True
            
        if key_pressed[pygame.K_a]:
            self.move_v_x -= self.delta_time * self.move_a
            self.move_v_x = max(self.move_v_x, -self.move_v_limit)
            any_key_pressed = True

        if key_pressed[pygame.K_d]:
            self.move_v_x += self.delta_time * self.move_a
            self.move_v_x = min(self.move_v_x, self.move_v_limit)
            any_key_pressed = True
            
        # 处理移动音效
        if self.sound_manager:
            if any_key_pressed:
                self.sound_manager.play_move_sound()
            else:
                self.sound_manager.stop_move_sound()

        # 应用摩擦力
        if not (key_pressed[pygame.K_w] or key_pressed[pygame.K_s]):
            self.move_v_y -= int(self.friction * self.move_v_y)

        if not (key_pressed[pygame.K_a] or key_pressed[pygame.K_d]):
            self.move_v_x -= int(self.friction * self.move_v_x)


    def move(self,direction=1):

        self.rect.y -= self.move_v_y * self.delta_time*direction
        self.rect.x += self.move_v_x * self.delta_time*direction

    def crash(self):
        if self.sound_manager:
            self.sound_manager.play_crash_sound()
        self.move(-1)
        self.move_v_y*=-1
        self.move_v_x*=-1


    def update(self):
        self.update_delta_time()
        self.input()
        self.move()



