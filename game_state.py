import pygame
from enum import Enum

class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    LEVEL_COMPLETE = "level_complete"
    GAME_OVER = "game_over"
    SETTINGS = "settings"
    MINESWEEPER = "minesweeper"
    SNAKE = "snake"

class GameStateManager:
    def __init__(self):
        self.current_state = GameState.MENU
        self.previous_state = None
        self.score = 0
        self.time_bonus = 0
        self.level_start_time = 0
        
    def change_state(self, new_state):
        self.previous_state = self.current_state
        self.current_state = new_state
        
    def go_back(self):
        if self.previous_state:
            self.current_state = self.previous_state
            self.previous_state = None
            
    def reset_game(self):
        self.score = 0
        self.time_bonus = 0
        self.level_start_time = pygame.time.get_ticks()
        
    def add_score(self, points):
        self.score += points
        
    def calculate_time_bonus(self):
        current_time = pygame.time.get_ticks()
        time_elapsed = (current_time - self.level_start_time) / 1000  # 转换为秒
        # 时间奖励：越快完成奖励越高
        self.time_bonus = max(0, 1000 - int(time_elapsed * 10))
        return self.time_bonus
