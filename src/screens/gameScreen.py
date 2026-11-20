from src.screens.screen import Screen, Screens, Font
from src.drawer import Drawer
import pygame as py
from src.game import Game
import random
import sys

class GameScreen(Screen):
    def __init__(self, display):
        self.next_screen: Screens = Screens.NONE
        game = Game()
        game.setup(sys.argv[1] if len(sys.argv) > 1 else "config.json")
    
        self.drawer = Drawer(game)
        self.caption_text = "Game Screen"
        self.heading = Font.S1.value.render("Game Screen", True, (255, 255, 255))
        self.quit = False
    
    def draw(self, screen):
        py.display.set_caption(self.caption_text)
        screen.fill((0, 0, 0))
        # screen.blit(self.heading, (50, 50))
        self.drawer.draw_maze(screen)
        
        # drawing the level status and info
        # self.drawer.draw_status(screen)

    def update(self):
        pass

    def event_handler(self, events):
        pass

