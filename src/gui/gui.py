import pygame as py
from pathlib import Path
from src.error import ConfigurationError
from src.gui.player import Player


class GUI:
    def __init__(self, icon: str):
        assets_path: Path = Path("assets")
        if (not assets_path.exists()):
            raise ConfigurationError("assets source not found")
        py.init()
        self.display = py.display
        self.screen = self.display.set_mode((500, 500))
        self.player = Player(
            cord=(250, 250), icon="assets/player.png", screen=self.screen)
        self.display.set_caption('Perana Labo')
        self.icon = py.image.load("assets/icon.png")
        self.display.set_icon(self.icon)
        self.running = True

        while self.running:
            for event in py.event.get():
                if self.quite(event):
                    self.running = False
                self.player.event(event)
            self.screen.fill((0, 0, 0))
            self.player.draw()
            self.display.update()
        
    
    def quite(self, e):
        return e.type == py.QUIT
    

