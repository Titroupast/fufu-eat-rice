import pygame

class Target(pygame.sprite.Sprite):
    def __init__(self,cenrt_x,cenrt_y):
        super().__init__()
        self.width=100
        self.height=100
        self.image_source = pygame.image.load('static/images/target.jpg').convert()
        self.image = pygame.transform.scale(self.image_source, (self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.center = (cenrt_x, cenrt_y)
        self.x = cenrt_x
        self.y = cenrt_y
        self.scale = 1
        self.scale_delta = 0.01

    def update(self):
        self.scale += self.scale_delta
        if self.scale > 1.1 or self.scale < 0.9:
            self.scale_delta = -self.scale_delta
        self.image = pygame.transform.scale(self.image_source, (self.width * self.scale, self.height * self.scale))
        center = self.rect.center
        self.rect = self.image.get_rect()
        self.rect.center = center