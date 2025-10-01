import pygame

class Wall(pygame.sprite.Sprite):
    def __init__(self,x,y,width,height):
        super().__init__()
        self.image=pygame.Surface((width,height))
        
        # 现代简洁的墙壁设计
        self.image.fill((50, 60, 80))  # 蓝灰色基调
        
        # 添加渐变效果
        for i in range(height):
            brightness = 50 + int(30 * (1 - i / height))  # 从上到下变暗
            color = (brightness, brightness + 10, brightness + 30)
            pygame.draw.line(self.image, color, (0, i), (width, i))
        
        # 添加边框
        pygame.draw.rect(self.image, (100, 120, 160), (0, 0, width, height), 2)
        
        # 添加高光
        if width > 4 and height > 4:
            pygame.draw.line(self.image, (120, 140, 180), (2, 2), (width-3, 2), 1)
            pygame.draw.line(self.image, (120, 140, 180), (2, 2), (2, height-3), 1)
        
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y



