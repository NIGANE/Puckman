from src.screens.screen import Screen, Screens, Font
import pygame as py


class LeaderboardScreen(Screen):
    def __init__(self) -> None:
        self.next_screen: Screens = Screens.NONE
        self.width: int
        self.height: int
        self.width, self.height = py.display.get_window_size()
        self.caption_text: str = "Leaderboard Screen"
        img: py.Surface = py.image.load('assets/leaderboard_bg.jpeg')
        img_rect = py.transform.scale(img, (self.width, self.height))
        self.quit = False

    def draw(self, screen):
        py.display.set_caption(self.caption_text)
        screen.fill((0, 0, 0))
        screen.blit(self.heading, (50, 50))

    def update(self, dt: float, surface: py.Surface):
        pass

    def event_handler(self, events):
        pass
