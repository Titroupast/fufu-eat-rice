#!/usr/bin/env python3
"""
测试扫雷游戏插旗功能的脚本
"""
import pygame
import sys
from minesweeper import ModernMinesweeper

def test_flag_functionality():
    """测试插旗功能"""
    pygame.init()
    
    # 创建测试窗口
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Minesweeper Flag Test")
    
    # 创建扫雷游戏实例
    game = ModernMinesweeper(screen)
    
    clock = pygame.time.Clock()
    running = True
    
    print("扫雷游戏插旗功能测试")
    print("操作说明:")
    print("- 左键: 揭开格子")
    print("- 右键: 插旗/取消旗帜")
    print("- 双击左键: 取消旗帜并揭开格子")
    print("- F键: 插旗/取消旗帜")
    print("- 空格键: 揭开格子(如有旗帜会先取消)")
    print("- R键: 重新开始")
    print("- ESC键: 退出")
    print("\n测试要点:")
    print("1. 游戏结束后不能插旗")
    print("2. 正确标记所有地雷可以获胜")
    print("3. 双击可以取消旗帜并揭开")
    
    while running:
        dt = clock.tick(60) / 1000.0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            result = game.handle_event(event)
            if result == "back_to_menu":
                running = False
        
        game.update(dt)
        game.draw(dt)
        
        pygame.display.flip()
    
    pygame.quit()
    print("测试结束")

if __name__ == "__main__":
    test_flag_functionality()
