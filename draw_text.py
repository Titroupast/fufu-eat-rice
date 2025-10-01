import pygame
from config import mikucolor

def draw_text(screen, text,size,x,y):
    font = pygame.font.Font(None, size)
    image=font.render(text,True,mikucolor)
    rect = image.get_rect()
    rect.center=(x,y)
    screen.blit(image,rect)
