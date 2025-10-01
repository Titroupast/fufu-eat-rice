import pygame
import math
from config import SCREEN_WIDTH, SCREEN_HEIGHT, mikucolor
from game_state import GameState
from glass_ui import GlassButton, GlassPanel, GlassProgressBar, ParticleField, GlassEffect

class Button:
    def __init__(self, x, y, width, height, text, color=(100, 100, 100), text_color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hover_color = (150, 150, 150)
        self.is_hovered = False
        # 使用支持中文的字体
        try:
            self.font = pygame.font.SysFont("PingFang SC,Helvetica Neue,Arial Unicode MS", 24)
        except:
            self.font = pygame.font.Font(None, 24)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False
    
    def draw(self, screen):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)
        
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

class UIManager:
    def __init__(self, screen):
        self.screen = screen
        # 尝试使用中文字体，如果没有则使用系统默认字体
        try:
            # macOS 系统中文字体
            self.font_large = pygame.font.SysFont("PingFang SC,Helvetica Neue,Arial Unicode MS", 48)
            self.font_medium = pygame.font.SysFont("PingFang SC,Helvetica Neue,Arial Unicode MS", 32)
            self.font_small = pygame.font.SysFont("PingFang SC,Helvetica Neue,Arial Unicode MS", 24)
        except:
            # 备用字体
            self.font_large = pygame.font.Font(None, 48)
            self.font_medium = pygame.font.Font(None, 32)
            self.font_small = pygame.font.Font(None, 24)
        
        # 创建液态玻璃效果按钮
        self.start_button = GlassButton(SCREEN_WIDTH//2 - 120, 300, 240, 60, "开始游戏", (100, 150, 255))
        self.settings_button = GlassButton(SCREEN_WIDTH//2 - 120, 380, 240, 60, "设置", (150, 100, 255))
        self.quit_button = GlassButton(SCREEN_WIDTH//2 - 120, 460, 240, 60, "退出游戏", (255, 100, 100))
        
        self.resume_button = GlassButton(SCREEN_WIDTH//2 - 120, 250, 240, 60, "继续游戏", (100, 255, 150))
        self.restart_button = GlassButton(SCREEN_WIDTH//2 - 120, 330, 240, 60, "重新开始", (255, 150, 100))
        self.menu_button = GlassButton(SCREEN_WIDTH//2 - 120, 410, 240, 60, "返回菜单", (150, 150, 255))
        
        self.next_level_button = GlassButton(SCREEN_WIDTH//2 - 120, 350, 240, 60, "下一关", (100, 255, 100))
        
        # 设置菜单按钮
        self.back_button = GlassButton(SCREEN_WIDTH//2 - 120, 500, 240, 60, "返回", (150, 150, 150))
        self.music_toggle_button = GlassButton(SCREEN_WIDTH//2 - 120, 200, 240, 60, "音乐: 开", (255, 200, 100))
        self.sfx_toggle_button = GlassButton(SCREEN_WIDTH//2 - 120, 280, 240, 60, "音效: 开", (100, 200, 255))
        
        # 创建背景粒子场
        self.particle_field = ParticleField(SCREEN_WIDTH, SCREEN_HEIGHT, 30)
        
        # 创建UI面板
        self.main_panel = GlassPanel(SCREEN_WIDTH//2 - 200, 150, 400, 400, (30, 50, 80))
        self.settings_panel = GlassPanel(SCREEN_WIDTH//2 - 200, 100, 400, 450, (50, 30, 80))
        
        # 游戏UI面板
        self.game_info_panel = GlassPanel(10, 10, 250, 100, (20, 40, 60))
        
    def draw_gradient_background(self, top_color, bottom_color):
        """绘制渐变背景"""
        for i in range(SCREEN_HEIGHT):
            ratio = i / SCREEN_HEIGHT
            r = int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio)
            g = int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio)
            b = int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, i), (SCREEN_WIDTH, i))
    
    def draw_glowing_text(self, text, x, y, font, color, glow_size=2):
        """绘制发光文字效果"""
        # 绘制发光效果（多层半透明文字）
        for offset in range(glow_size, 0, -1):
            glow_alpha = 50 + (glow_size - offset) * 20
            glow_color = (*color[:3], glow_alpha) if len(color) > 3 else (*color, glow_alpha)
            
            for dx in [-offset, 0, offset]:
                for dy in [-offset, 0, offset]:
                    if dx == 0 and dy == 0:
                        continue
                    glow_surface = font.render(text, True, glow_color[:3])
                    glow_rect = glow_surface.get_rect(center=(x + dx, y + dy))
                    
                    # 创建带alpha的表面
                    temp_surface = pygame.Surface(glow_surface.get_size(), pygame.SRCALPHA)
                    temp_surface.fill(glow_color)
                    temp_surface.blit(glow_surface, (0, 0), special_flags=pygame.BLEND_MULT)
                    self.screen.blit(temp_surface, glow_rect)
        
        # 绘制主文字
        text_surface = font.render(text, True, color[:3])
        text_rect = text_surface.get_rect(center=(x, y))
        self.screen.blit(text_surface, text_rect)
        
    def draw_main_menu(self, dt=1/60):
        # 渐变背景
        self.draw_gradient_background((20, 30, 50), (60, 80, 120))
        
        # 绘制粒子场
        self.particle_field.update(dt)
        self.particle_field.draw(self.screen)
        
        # 绘制主面板
        self.main_panel.update(dt)
        self.main_panel.draw(self.screen)
        
        # 游戏标题（带发光效果）
        title_text = "fufu吃大米"
        self.draw_glowing_text(title_text, SCREEN_WIDTH//2, 200, self.font_large, mikucolor, 3)
        
        # 副标题
        subtitle_text = "迷宫冒险 - 液态玻璃版"
        subtitle = self.font_medium.render(subtitle_text, True, (200, 220, 255))
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH//2, 250))
        self.screen.blit(subtitle, subtitle_rect)
        
        # 更新和绘制按钮
        self.start_button.update(dt)
        self.settings_button.update(dt)
        self.quit_button.update(dt)
        
        self.start_button.draw(self.screen)
        self.settings_button.draw(self.screen)
        self.quit_button.draw(self.screen)
        
    def draw_pause_menu(self, dt=1/60):
        # 毛玻璃模糊效果覆盖层
        overlay = GlassEffect.create_frosted_glass(SCREEN_WIDTH, SCREEN_HEIGHT, (0, 0, 50), 150)
        self.screen.blit(overlay, (0, 0))
        
        # 绘制主面板
        self.main_panel.update(dt)
        self.main_panel.draw(self.screen)
        
        # 暂停标题（发光效果）
        self.draw_glowing_text("游戏暂停", SCREEN_WIDTH//2, 180, self.font_large, mikucolor, 3)
        
        # 更新和绘制按钮
        self.resume_button.update(dt)
        self.restart_button.update(dt)
        self.menu_button.update(dt)
        
        self.resume_button.draw(self.screen)
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        
    def draw_level_complete(self, level, score, time_bonus, dt=1/60):
        # 庆祝色彩的渐变背景
        self.draw_gradient_background((20, 50, 20), (50, 100, 50))
        
        # 绘制粒子场
        self.particle_field.update(dt)
        self.particle_field.draw(self.screen)
        
        # 绘制主面板
        self.main_panel.update(dt)
        self.main_panel.draw(self.screen)
        
        # 完成标题（发光效果）
        self.draw_glowing_text("关卡完成！", SCREEN_WIDTH//2, 180, self.font_large, (100, 255, 100), 4)
        
        # 显示统计信息（带玻璃效果背景）
        info_panel = GlassEffect.create_glass_surface(300, 120, (50, 100, 50), 100)
        info_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, 220, 300, 120)
        self.screen.blit(info_panel, info_rect)
        
        level_text = self.font_medium.render(f"关卡 {level}", True, (255, 255, 255))
        level_rect = level_text.get_rect(center=(SCREEN_WIDTH//2, 250))
        self.screen.blit(level_text, level_rect)
        
        score_text = self.font_medium.render(f"得分: {score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, 280))
        self.screen.blit(score_text, score_rect)
        
        bonus_text = self.font_medium.render(f"时间奖励: {time_bonus}", True, (255, 255, 100))
        bonus_rect = bonus_text.get_rect(center=(SCREEN_WIDTH//2, 310))
        self.screen.blit(bonus_text, bonus_rect)
        
        # 更新和绘制按钮
        self.next_level_button.update(dt)
        self.next_level_button.draw(self.screen)
        
    def draw_game_over(self, final_score, dt=1/60):
        # 金色渐变背景
        self.draw_gradient_background((50, 30, 10), (100, 60, 20))
        
        # 绘制粒子场
        self.particle_field.update(dt)
        self.particle_field.draw(self.screen)
        
        # 绘制主面板
        self.main_panel.update(dt)
        self.main_panel.draw(self.screen)
        
        # 游戏结束标题（发光效果）
        self.draw_glowing_text("游戏完成！", SCREEN_WIDTH//2, 180, self.font_large, (255, 215, 0), 4)
        
        # 最终得分面板
        score_panel = GlassEffect.create_glass_surface(300, 80, (100, 60, 20), 120)
        score_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, 230, 300, 80)
        self.screen.blit(score_panel, score_rect)
        
        score_text = self.font_medium.render(f"最终得分: {final_score}", True, (255, 255, 255))
        score_text_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, 270))
        self.screen.blit(score_text, score_text_rect)
        
        # 感谢信息
        thanks_text = self.font_small.render("感谢游玩液态玻璃版！", True, (200, 220, 255))
        thanks_rect = thanks_text.get_rect(center=(SCREEN_WIDTH//2, 320))
        self.screen.blit(thanks_text, thanks_rect)
        
        # 更新和绘制按钮
        self.restart_button.update(dt)
        self.menu_button.update(dt)
        
        self.restart_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        
    def draw_settings_menu(self, sound_manager, dt=1/60):
        # 设置专用的渐变背景
        self.draw_gradient_background((30, 20, 50), (70, 50, 100))
        
        # 绘制粒子场
        self.particle_field.update(dt)
        self.particle_field.draw(self.screen)
        
        # 绘制设置面板
        self.settings_panel.update(dt)
        self.settings_panel.draw(self.screen)
        
        # 设置标题（发光效果）
        self.draw_glowing_text("游戏设置", SCREEN_WIDTH//2, 150, self.font_large, (200, 150, 255), 3)
        
        # 更新按钮文本
        self.music_toggle_button.text = f"音乐: {'开' if sound_manager.music_enabled else '关'}"
        self.sfx_toggle_button.text = f"音效: {'开' if sound_manager.sfx_enabled else '关'}"
        
        # 音量显示面板
        vol_panel = GlassEffect.create_glass_surface(280, 120, (50, 30, 80), 100)
        vol_rect = pygame.Rect(SCREEN_WIDTH//2 - 140, 340, 280, 120)
        self.screen.blit(vol_panel, vol_rect)
        
        music_vol_text = self.font_small.render(f"音乐音量: {int(sound_manager.music_volume * 100)}%", True, (255, 255, 255))
        music_vol_rect = music_vol_text.get_rect(center=(SCREEN_WIDTH//2, 370))
        self.screen.blit(music_vol_text, music_vol_rect)
        
        sfx_vol_text = self.font_small.render(f"音效音量: {int(sound_manager.sfx_volume * 100)}%", True, (255, 255, 255))
        sfx_vol_rect = sfx_vol_text.get_rect(center=(SCREEN_WIDTH//2, 430))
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
        self.game_info_panel.update(dt)
        self.game_info_panel.draw(self.screen)
        
        # 关卡信息
        level_text = self.font_small.render(f"关卡: {level}", True, (255, 255, 255))
        self.screen.blit(level_text, (20, 25))
        
        # 得分
        score_text = self.font_small.render(f"得分: {score}", True, (255, 255, 255))
        self.screen.blit(score_text, (20, 50))
        
        # 剩余星星
        stars_text = self.font_small.render(f"剩余星星: {stars_remaining}", True, (255, 255, 100))
        self.screen.blit(stars_text, (20, 75))
        
        # 操作提示面板
        hint_panel = GlassEffect.create_glass_surface(200, 60, (20, 40, 60), 100)
        hint_rect = pygame.Rect(SCREEN_WIDTH - 210, 10, 200, 60)
        self.screen.blit(hint_panel, hint_rect)
        
        hint_text1 = self.font_small.render("WASD移动", True, (200, 220, 255))
        self.screen.blit(hint_text1, (SCREEN_WIDTH - 190, 25))
        
        hint_text2 = self.font_small.render("ESC暂停", True, (200, 220, 255))
        self.screen.blit(hint_text2, (SCREEN_WIDTH - 190, 45))
        
    def handle_main_menu_events(self, event):
        if self.start_button.handle_event(event):
            return "start"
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
