from src.screens.screen import Screen
import pygame as py

class MenuScreen(Screen):
    def __init__(self):
        self.next_screen = None
        self.font = py.freetype.Font(None, 36)
        self.static_text = "Press 1: Start Game | Press 2: Leaderboard"
    
    def draw(self, screen):

        py.display.set_caption(self.__class__.__name__)

        screen.fill((0, 0, 0))
        self.font.render_to(self.screen, (50, 50), self.static_text, (255, 255, 255))

    def update(self):
        pass

    def event_handler(self, events):
        for event in events:
            if event.type == py.KEYDOWN:
                if event.key == py.K_1:
                    self.next_screen = "GAME"
                elif event.key == py.K_2:
                    self.next_screen = "LEADERBOARD"
                elif event.key == py.K_3:
                    self.next_screen = "GAME_OVER"

