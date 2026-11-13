import pygame as py
from pathlib import Path
from src.error import ConfigurationError
from src.player import Player
from src.gui.screens.menuScreen import MenuScreen


class GUI:
    def __init__(self, icon: str):
        assets_path: Path = Path("assets")
        if (not assets_path.exists()):
            raise ConfigurationError("assets source not found")
        py.init()
        self.screen = py.display.set_mode((500, 500))
        py.display.set_icon(self.icon)
        self.icon = py.image.load("assets/icon.png")
        self.running = True
        clock = py.time.Clock()
         

        while running:
            events = py.event.get()
            
            for event in events:
                if event.type == py.QUIT:
                    running = False

            # 3. Delegate events, updates, and drawing to the CURRENT active screen
            current_screen.handle_events(events)
            current_screen.update()
            current_screen.draw(screen)

            # 4. Check if the active screen triggered a transition request
            if current_screen.next_screen is not None:
                target = current_screen.next_screen
                
            
                # if target == "GAME":
                #     current_screen = GameScreen()
                # elif target == "LEADERBOARD":
                #     current_screen = LeaderboardScreen()
                # elif target == "GAME_OVER":
                #     current_screen = GameOverScreen()
                # elif target == "MENU":
                #     current_screen = MenuScreen()


            py.display.update()
            clock.tick(60)

        py.quit()
    
    def quite(self, e):
        return e.type == py.QUIT
    

