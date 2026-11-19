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
    def __init__(self):
        assets_path: Path = Path("assets")
        if (not assets_path.exists()):
            raise ConfigurationError("assets source not found")
        py.init()

        displays = py.display.get_desktop_sizes()
        screen_width, screen_height = displays[0]
        width = 1000 if screen_width <= 1600 else 1300
        height = 750 if screen_height <= 900 else 900
        self.screen = py.display.set_mode((width, height))

        self.display = Displays.SMALL 

        
        self.icon = py.image.load(assets_path / "icon.png")
        self.running = True
        clock = py.time.Clock()
        current_screen = GameScreen(self.display)

        while self.running:
            events = py.event.get()
            py.display.set_icon(self.icon)

            for event in events:
                if event.type == py.QUIT:
                    self.running = False

            current_screen.draw(self.screen)
            current_screen.event_handler(events)
            current_screen.update()
            if current_screen.next_screen is not None:
                if current_screen.next_screen == Screens.MENUSCREEN:
                    current_screen = MenuScreen(self.display)
                elif current_screen.next_screen == Screens.GAMESCREEN:
                    current_screen = GameScreen(self.display)
                elif current_screen.next_screen == Screens.LEADERBOARDSCREEN:
                    current_screen = LeaderboardScreen(self.display)
                elif current_screen.next_screen == Screens.GAMEOVERSCREEN:
                    current_screen = GameOverScreen(self.display)
                current_screen.next_screen = None
            if (current_screen.quit):
                break

            py.display.update()
            clock.tick(60)

        py.quit()

    def quite(self, e):
        return e.type == py.QUIT
