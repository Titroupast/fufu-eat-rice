import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, mikucolor
from game_state import GameState
from simple_ui import ModernButton, ModernPanel, ProgressBar, draw_gradient_background, draw_text_with_shadow

class EnglishUIManager:
    def __init__(self, screen):
        self.screen = screen
        
        # 字体设置
        self.font_large = pygame.font.Font(None, 64)
        self.font_medium = pygame.font.Font(None, 40)
        self.font_small = pygame.font.Font(None, 28)
        
        # 创建按钮
        self.start_button = ModernButton(SCREEN_WIDTH//2 - 120, 260, 240, 50, "Maze Adventure", (70, 130, 180))
        self.minesweeper_button = ModernButton(SCREEN_WIDTH//2 - 120, 320, 240, 50, "Minesweeper", (180, 100, 70))
        self.snake_button = ModernButton(SCREEN_WIDTH//2 - 120, 380, 240, 50, "Snake Game", (100, 180, 70))
        self.settings_button = ModernButton(SCREEN_WIDTH//2 - 120, 440, 240, 50, "Settings", (120, 100, 180))
        self.quit_button = ModernButton(SCREEN_WIDTH//2 - 120, 500, 240, 50, "Quit", (180, 70, 70))
        
        self.resume_button = ModernButton(SCREEN_WIDTH//2 - 120, 280, 240, 50, "Resume", (100, 180, 100))
        self.restart_button = ModernButton(SCREEN_WIDTH//2 - 120, 340, 240, 50, "Restart", (180, 140, 70))
        self.menu_button = ModernButton(SCREEN_WIDTH//2 - 120, 400, 240, 50, "Main Menu", (120, 120, 180))
        
        self.next_level_button = ModernButton(SCREEN_WIDTH//2 - 120, 380, 240, 50, "Next Level", (100, 180, 100))
        
        # 设置菜单按钮
        self.back_button = ModernButton(SCREEN_WIDTH//2 - 120, 450, 240, 50, "Back", (120, 120, 120))
        self.music_toggle_button = ModernButton(SCREEN_WIDTH//2 - 120, 250, 240, 50, "Music: ON", (180, 140, 70))
        self.sfx_toggle_button = ModernButton(SCREEN_WIDTH//2 - 120, 320, 240, 50, "Sound: ON", (70, 140, 180))
        
        # 创建面板
        self.main_panel = ModernPanel(SCREEN_WIDTH//2 - 180, 180, 360, 380, (30, 40, 60), (80, 100, 140))
        self.settings_panel = ModernPanel(SCREEN_WIDTH//2 - 180, 150, 360, 350, (40, 30, 60), (100, 80, 140))
        self.game_info_panel = ModernPanel(10, 10, 280, 90, (20, 30, 50), (60, 80, 120))
        
    def draw_main_menu(self, dt=1/60):
        # 渐变背景
        draw_gradient_background(self.screen, (30, 40, 60), (60, 80, 120))
        
        # 绘制主面板
        self.main_panel.draw(self.screen)
        
        # 游戏标题
        draw_text_with_shadow(self.screen, "Fufu's Maze Adventure", 
                             SCREEN_WIDTH//2, 150, self.font_large, (255, 255, 255))
        
        # 副标题
        draw_text_with_shadow(self.screen, "Choose your adventure!", 
                             SCREEN_WIDTH//2, 200, self.font_small, (200, 220, 255))
        
        # 更新和绘制按钮
        self.start_button.update(dt)
        self.minesweeper_button.update(dt)
        self.snake_button.update(dt)
        self.settings_button.update(dt)
        self.quit_button.update(dt)
        
        self.start_button.draw(self.screen)
        self.minesweeper_button.draw(self.screen)
        self.snake_button.draw(self.screen)
        self.settings_button.draw(self.screen)
        self.quit_button.draw(self.screen)
        
    def draw_pause_menu(self, dt=1/60):
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # 绘制主面板
        self.main_panel.draw(self.screen)
        
        # 暂停标题
        draw_text_with_shadow(self.screen, "Game Paused", 
                             SCREEN_WIDTH//2, 180, self.font_large, (255, 255, 255))
        
        # 更新和绘制按钮
        self.resume_button.update(dt)
        self.restart_button.update(dt)
        self.menu_button.update(dt)
        
        self.resume_button.draw(self.screen)
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        
    def draw_level_complete(self, level, score, time_bonus, dt=1/60):
        # 庆祝色彩的渐变背景
        draw_gradient_background(self.screen, (20, 60, 20), (40, 100, 40))
        
        # 绘制主面板
        self.main_panel.draw(self.screen)
        
        # 完成标题
        draw_text_with_shadow(self.screen, "Level Complete!", 
                             SCREEN_WIDTH//2, 150, self.font_large, (100, 255, 100))
        
        # 显示统计信息
        info_panel = ModernPanel(SCREEN_WIDTH//2 - 150, 200, 300, 120, (40, 60, 40), (80, 120, 80))
        info_panel.draw(self.screen)
        
        level_text = self.font_medium.render(f"Level {level}", True, (255, 255, 255))
        level_rect = level_text.get_rect(center=(SCREEN_WIDTH//2, 230))
        self.screen.blit(level_text, level_rect)
        
        score_text = self.font_medium.render(f"Score: {score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, 260))
        self.screen.blit(score_text, score_rect)
        
        bonus_text = self.font_medium.render(f"Time Bonus: {time_bonus}", True, (255, 255, 100))
        bonus_rect = bonus_text.get_rect(center=(SCREEN_WIDTH//2, 290))
        self.screen.blit(bonus_text, bonus_rect)
        
        # 更新和绘制按钮
        self.next_level_button.update(dt)
        self.next_level_button.draw(self.screen)
        
    def draw_game_over(self, final_score, dt=1/60):
        # 金色渐变背景
        draw_gradient_background(self.screen, (60, 40, 20), (120, 80, 40))
        
        # 绘制主面板
        self.main_panel.draw(self.screen)
        
        # 游戏结束标题
        draw_text_with_shadow(self.screen, "Game Complete!", 
                             SCREEN_WIDTH//2, 150, self.font_large, (255, 215, 0))
        
        # 最终得分面板
        score_panel = ModernPanel(SCREEN_WIDTH//2 - 150, 200, 300, 80, (80, 60, 40), (140, 120, 80))
        score_panel.draw(self.screen)
        
        score_text = self.font_medium.render(f"Final Score: {final_score}", True, (255, 255, 255))
        score_text_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, 240))
        self.screen.blit(score_text, score_text_rect)
        
        # 感谢信息
        thanks_text = self.font_small.render("Thanks for playing!", True, (200, 220, 255))
        thanks_rect = thanks_text.get_rect(center=(SCREEN_WIDTH//2, 300))
        self.screen.blit(thanks_text, thanks_rect)
        
        # 更新和绘制按钮
        self.restart_button.update(dt)
        self.menu_button.update(dt)
        
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        
    def draw_settings_menu(self, sound_manager, dt=1/60):
        # 设置专用的渐变背景
        draw_gradient_background(self.screen, (40, 30, 60), (80, 60, 120))
        
        # 绘制设置面板
        self.settings_panel.draw(self.screen)
        
        # 设置标题
        draw_text_with_shadow(self.screen, "Settings", 
                             SCREEN_WIDTH//2, 120, self.font_large, (200, 150, 255))
        
        # 更新按钮文本
        self.music_toggle_button.text = f"Music: {'ON' if sound_manager.music_enabled else 'OFF'}"
        self.sfx_toggle_button.text = f"Sound: {'ON' if sound_manager.sfx_enabled else 'OFF'}"
        
        # 音量显示面板
        vol_panel = ModernPanel(SCREEN_WIDTH//2 - 140, 380, 280, 60, (50, 40, 70), (100, 80, 140))
        vol_panel.draw(self.screen)
        
        music_vol_text = self.font_small.render(f"Music Volume: {int(sound_manager.music_volume * 100)}%", 
                                               True, (255, 255, 255))
        music_vol_rect = music_vol_text.get_rect(center=(SCREEN_WIDTH//2, 400))
        self.screen.blit(music_vol_text, music_vol_rect)
        
        sfx_vol_text = self.font_small.render(f"Sound Volume: {int(sound_manager.sfx_volume * 100)}%", 
                                             True, (255, 255, 255))
        sfx_vol_rect = sfx_vol_text.get_rect(center=(SCREEN_WIDTH//2, 420))
        self.screen.blit(sfx_vol_text, sfx_vol_rect)
        
        # 更新和绘制按钮
        self.music_toggle_button.update(dt)
        self.sfx_toggle_button.update(dt)
        self.back_button.update(dt)
        
        self.music_toggle_button.draw(self.screen)
        self.sfx_toggle_button.draw(self.screen)
        self.back_button.draw(self.screen)
        
    def draw_game_ui(self, level, score, stars_remaining, dt=1/60):
        # 绘制游戏信息面板
        self.game_info_panel.draw(self.screen)
        
        # 关卡信息
        level_text = self.font_small.render(f"Level: {level}", True, (255, 255, 255))
        self.screen.blit(level_text, (20, 25))
        
        # 得分
        score_text = self.font_small.render(f"Score: {score}", True, (255, 255, 255))
        self.screen.blit(score_text, (20, 50))
        
        # 剩余星星
        stars_text = self.font_small.render(f"Stars Left: {stars_remaining}", True, (255, 255, 100))
        self.screen.blit(stars_text, (20, 75))
        
        # 操作提示面板
        hint_panel = ModernPanel(SCREEN_WIDTH - 210, 10, 200, 60, (20, 30, 50), (60, 80, 120))
        hint_panel.draw(self.screen)
        
        hint_text1 = self.font_small.render("WASD to move", True, (200, 220, 255))
        self.screen.blit(hint_text1, (SCREEN_WIDTH - 190, 25))
        
        hint_text2 = self.font_small.render("ESC to pause", True, (200, 220, 255))
        self.screen.blit(hint_text2, (SCREEN_WIDTH - 190, 45))
        
    def handle_main_menu_events(self, event):
        if self.start_button.handle_event(event):
            return "start"
        elif self.minesweeper_button.handle_event(event):
            return "minesweeper"
        elif self.snake_button.handle_event(event):
            return "snake"
        elif self.settings_button.handle_event(event):
            return "settings"
        elif self.quit_button.handle_event(event):
            return "quit"
        return None
        
    def handle_pause_menu_events(self, event):
        if self.resume_button.handle_event(event):
            return "resume"
        elif self.restart_button.handle_event(event):
            return "restart"
        elif self.menu_button.handle_event(event):
            return "menu"
        return None
        
    def handle_level_complete_events(self, event):
        if self.next_level_button.handle_event(event):
            return "next_level"
        return None
        
    def handle_game_over_events(self, event):
        if self.restart_button.handle_event(event):
            return "restart"
        elif self.menu_button.handle_event(event):
            return "menu"
        return None
        
    def handle_settings_events(self, event):
        if self.music_toggle_button.handle_event(event):
            return "toggle_music"
        elif self.sfx_toggle_button.handle_event(event):
            return "toggle_sfx"
        elif self.back_button.handle_event(event):
            return "back"
        return None
