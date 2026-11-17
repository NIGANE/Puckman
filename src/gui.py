import pygame as py
from pathlib import Path
from src.error import ConfigurationError
from src.player import Player
from src.screens.menuScreen import MenuScreen
from src.screens.screen import Screens, Displays
from src.screens.gameoverScreen import GameOverScreen
from src.screens.gameScreen import GameScreen
from src.screens.leaderboardScreen import LeaderboardScreen


class GUI:
    def __init__(self, icon: str):
        assets_path: Path = Path("assets")
        if (not assets_path.exists()):
            raise ConfigurationError("assets source not found")
        py.init()
        displays = py.display.get_desktop_sizes()
        screen_width, screen_height = displays[0]

        width = 1000 if screen_width <= 1600 else 1000
        height = 750 if screen_height <= 900 else 900
        self.display = Displays.SMALL 
        self.screen = py.display.set_mode((width, height))

        self.bg_image = py.image.load(assets_path / "bg_home.jpg")
        self.bg = py.transform.scale(self.bg_image, (width, height))
        self.icon = py.image.load(assets_path / icon)
        self.running = True
        clock = py.time.Clock()
        py.display.set_icon(self.icon)
        current_screen = MenuScreen(self.display)

        while self.running:
            self.screen.blit(self.bg, (0, 0))
            events = py.event.get()

            for event in events:
                if event.type == py.QUIT:
                    self.running = False

            current_screen.draw(self.screen)
            current_screen.event_handler(events)
            current_screen.update()
            if (current_screen.quit):
                break

            py.display.update()
            clock.tick(60)

        py.quit()

    def quite(self, e):
        return e.type == py.QUIT
