import pygame

class SoundManager:
    def __init__(self):
        self.sounds = {}
        self.music_volume = 0.4
        self.sfx_volume = 0.3
        self.music_enabled = True
        self.sfx_enabled = True
        
        # 加载音效
        try:
            self.sounds['eat'] = pygame.mixer.Sound('static/songs/eat.wav')
            self.sounds['crash'] = pygame.mixer.Sound('static/songs/crash.mp3')
            self.sounds['success'] = pygame.mixer.Sound('static/songs/success.wav')
            self.sounds['move'] = pygame.mixer.Sound('static/songs/move.mp3')
            
            # 设置音效音量
            for sound in self.sounds.values():
                sound.set_volume(self.sfx_volume)
                
        except pygame.error as e:
            print(f"无法加载音效文件: {e}")
            
        # 专用通道
        self.eat_channel = pygame.mixer.Channel(6)
        self.move_channel = pygame.mixer.Channel(7)
        
    def play_sound(self, sound_name, channel=None):
        """播放音效"""
        if not self.sfx_enabled or sound_name not in self.sounds:
            return
            
        if channel:
            channel.play(self.sounds[sound_name])
        else:
            self.sounds[sound_name].play()
            
    def stop_sound(self, channel):
        """停止指定通道的音效"""
        if channel and channel.get_busy():
            channel.stop()
            
    def play_eat_sound(self):
        """播放吃星星音效"""
        self.play_sound('eat', self.eat_channel)
        
    def play_crash_sound(self):
        """播放撞墙音效"""
        self.play_sound('crash')
        
    def play_success_sound(self):
        """播放成功音效"""
        if self.eat_channel.get_busy():
            self.eat_channel.stop()
        self.play_sound('success')
        
    def play_move_sound(self):
        """播放移动音效"""
        if not self.move_channel.get_busy():
            self.play_sound('move', self.move_channel)
            
    def stop_move_sound(self):
        """停止移动音效"""
        self.stop_sound(self.move_channel)
        
    def set_music_volume(self, volume):
        """设置背景音乐音量 (0.0 - 1.0)"""
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)
        
    def set_sfx_volume(self, volume):
        """设置音效音量 (0.0 - 1.0)"""
        self.sfx_volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sfx_volume)
            
    def toggle_music(self):
        """切换背景音乐开关"""
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            pygame.mixer.music.set_volume(self.music_volume)
        else:
            pygame.mixer.music.set_volume(0)
            
    def toggle_sfx(self):
        """切换音效开关"""
        self.sfx_enabled = not self.sfx_enabled
        if not self.sfx_enabled:
            # 停止所有正在播放的音效
            self.stop_sound(self.eat_channel)
            self.stop_sound(self.move_channel)
            
    def load_music(self, music_file):
        """加载背景音乐"""
        try:
            pygame.mixer.music.load(music_file)
            pygame.mixer.music.set_volume(self.music_volume if self.music_enabled else 0)
        except pygame.error as e:
            print(f"无法加载音乐文件: {e}")
            
    def play_music(self, loops=-1):
        """播放背景音乐"""
        try:
            pygame.mixer.music.play(loops)
        except pygame.error as e:
            print(f"无法播放音乐: {e}")
            
    def stop_music(self):
        """停止背景音乐"""
        pygame.mixer.music.stop()
