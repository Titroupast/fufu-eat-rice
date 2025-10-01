import pygame
import sys

from config import SCREEN_WIDTH, FPS, SCREEN_HEIGHT
from gamemanager import GameManager
from game_state import GameState, GameStateManager
from english_ui_manager import EnglishUIManager
from sound_manager import SoundManager
from minesweeper import ModernMinesweeper
from snake_game import SnakeGame

# 初始化pygame
pygame.init()
pygame.font.init()
pygame.mixer.init()

# 创建屏幕和时钟
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("Fufu's Maze Adventure")

# 游戏管理器
game_state_manager = GameStateManager()
ui_manager = EnglishUIManager(screen)
sound_manager = SoundManager()
game_manager = None
minesweeper_game = None
snake_game = None

# 音乐设置
sound_manager.load_music("static/songs/菅野祐悟 - Killer.mp3")
sound_manager.play_music()

# 游戏变量
success_time = -1
level_complete_delay = 2000  # 2秒延迟

def start_new_game():
    global game_manager
    game_state_manager.reset_game()
    game_state_manager.level_start_time = pygame.time.get_ticks()
    game_manager = GameManager(screen, level=1)
    game_state_manager.change_state(GameState.PLAYING)

def restart_current_level():
    global game_manager
    if game_manager:
        game_manager.reset_level()
        game_state_manager.level_start_time = pygame.time.get_ticks()

# 主游戏循环
running = True
while running:
    dt = clock.tick(FPS) / 1000.0  # 转换为秒
    
    # 事件处理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        # 键盘事件
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if game_state_manager.current_state == GameState.PLAYING:
                    game_state_manager.change_state(GameState.PAUSED)
                elif game_state_manager.current_state == GameState.PAUSED:
                    game_state_manager.change_state(GameState.PLAYING)
        
        # 根据当前状态处理UI事件
        if game_state_manager.current_state == GameState.MENU:
            action = ui_manager.handle_main_menu_events(event)
            if action == "start":
                start_new_game()
            elif action == "minesweeper":
                minesweeper_game = ModernMinesweeper(screen, sound_manager)
                game_state_manager.change_state(GameState.MINESWEEPER)
            elif action == "snake":
                snake_game = SnakeGame(screen, sound_manager)
                game_state_manager.change_state(GameState.SNAKE)
            elif action == "settings":
                game_state_manager.change_state(GameState.SETTINGS)
            elif action == "quit":
                running = False
                
        elif game_state_manager.current_state == GameState.PAUSED:
            action = ui_manager.handle_pause_menu_events(event)
            if action == "resume":
                game_state_manager.change_state(GameState.PLAYING)
            elif action == "restart":
                restart_current_level()
                game_state_manager.change_state(GameState.PLAYING)
            elif action == "menu":
                game_state_manager.change_state(GameState.MENU)
                
        elif game_state_manager.current_state == GameState.LEVEL_COMPLETE:
            action = ui_manager.handle_level_complete_events(event)
            if action == "next_level":
                has_next = game_manager.next_level()
                if has_next:
                    game_state_manager.level_start_time = pygame.time.get_ticks()
                    game_state_manager.change_state(GameState.PLAYING)
                else:
                    game_state_manager.change_state(GameState.GAME_OVER)
                    
        elif game_state_manager.current_state == GameState.GAME_OVER:
            action = ui_manager.handle_game_over_events(event)
            if action == "restart":
                start_new_game()
            elif action == "menu":
                game_state_manager.change_state(GameState.MENU)
                
        elif game_state_manager.current_state == GameState.SETTINGS:
            action = ui_manager.handle_settings_events(event)
            if action == "toggle_music":
                sound_manager.toggle_music()
            elif action == "toggle_sfx":
                sound_manager.toggle_sfx()
            elif action == "back":
                game_state_manager.go_back()
                
        elif game_state_manager.current_state == GameState.MINESWEEPER:
            if minesweeper_game:
                result = minesweeper_game.handle_event(event)
                if result == "back_to_menu":
                    game_state_manager.change_state(GameState.MENU)
                    
        elif game_state_manager.current_state == GameState.SNAKE:
            if snake_game:
                result = snake_game.handle_event(event)
                if result == "back_to_menu":
                    game_state_manager.change_state(GameState.MENU)
    
    # 游戏逻辑更新
    if game_state_manager.current_state == GameState.PLAYING:
        if success_time != -1:
            # 关卡完成后的延迟处理
            if pygame.time.get_ticks() - success_time > level_complete_delay:
                # 计算得分
                time_bonus = game_state_manager.calculate_time_bonus()
                level_score = 1000 + time_bonus  # 基础分数 + 时间奖励
                game_state_manager.add_score(level_score)
                
                game_state_manager.change_state(GameState.LEVEL_COMPLETE)
                success_time = -1
        else:
            # 正常游戏更新
            if game_manager and game_manager.update(dt):
                success_time = pygame.time.get_ticks()
    
    # 扫雷游戏更新
    elif game_state_manager.current_state == GameState.MINESWEEPER:
        if minesweeper_game:
            minesweeper_game.update(dt)
    
    # 贪吃蛇游戏更新
    elif game_state_manager.current_state == GameState.SNAKE:
        if snake_game:
            snake_game.update(dt)
    
    # 渲染
    if game_state_manager.current_state == GameState.MENU:
        ui_manager.draw_main_menu(dt)
        
    elif game_state_manager.current_state == GameState.PLAYING:
        screen.fill((255, 255, 255))
        if game_manager:
            game_manager.update(dt)
            ui_manager.draw_game_ui(
                game_manager.level, 
                game_state_manager.score,
                game_manager.get_stars_remaining(),
                dt
            )
            
    elif game_state_manager.current_state == GameState.PAUSED:
        # 继续显示游戏画面
        if game_manager:
            screen.fill((255, 255, 255))
            # 绘制游戏对象但不更新逻辑
            game_manager.stars.draw(screen)
            game_manager.targets.draw(screen)
            screen.blit(game_manager.player.image, game_manager.player.rect)
            game_manager.walls.draw(screen)
            game_manager.particle_system.draw(screen)
        ui_manager.draw_pause_menu(dt)
        
    elif game_state_manager.current_state == GameState.LEVEL_COMPLETE:
        ui_manager.draw_level_complete(
            game_manager.level, 
            game_state_manager.score,
            game_state_manager.time_bonus,
            dt
        )
        
    elif game_state_manager.current_state == GameState.GAME_OVER:
        ui_manager.draw_game_over(game_state_manager.score, dt)
        
    elif game_state_manager.current_state == GameState.SETTINGS:
        ui_manager.draw_settings_menu(sound_manager, dt)
        
    elif game_state_manager.current_state == GameState.MINESWEEPER:
        if minesweeper_game:
            minesweeper_game.draw(dt)
            
    elif game_state_manager.current_state == GameState.SNAKE:
        if snake_game:
            snake_game.draw(dt)
    
    pygame.display.flip()

pygame.quit()
sys.exit()

