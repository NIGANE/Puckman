from src.screens.screen import Screen, Screens, Font
from src.engine import Engine
import pygame as py

class GameScreen(Screen):
    def __init__(self, display):
        self.next_screen: Screens = None
        self.engine = Engine()
        self.caption_text = "Game Screen"
        self.heading = Font.S1.value.render("Game Screen", True, (255, 255, 255))
        self.quit = False
    
    def draw(self, screen):
        py.display.set_caption(self.caption_text)
        screen.fill((0, 0, 0))
        screen.blit(self.heading, (50, 50))
        self.engine.draw_maze(screen)

    def update(self):
        pass

    def event_handler(self, events):
        pass

