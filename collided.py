import pygame
import math

def collided_cric(a,b):
    x1,y1=a.rect.center
    x2,y2=b.rect.center
    dx=x2-x1
    dy=y2-y1
    if math.sqrt(dx*dx+dy*dy) < 50:
        return True
    return False

