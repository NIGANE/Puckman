
from src.screens.screen import Screen, Screens, Font, Colors
import pygame as py
from src.button import Button


class MenuScreen(Screen):
    def __init__(self):
        self.next_screen: Screens = None
        self.caption_text = "Menu"
        self.width, self.height = py.display.get_surface().get_size()
        self.text_surface = Font.H1.value.render("Header", True, Colors.WHITE.value)
        self.text_rect = self.text_surface.get_rect(center=(self.width // 2, 200))
        self.start_btn = Button(
            (self.width // 2, (self.height // 2)),
            "start".upper(),
            300,
            90
        ) 
        self.exit_btn = Button(
            (self.width // 2, (self.height // 2) + 110),
            "exit".upper(),
            300,
            90
        )        
    
    def draw(self, screen):
        py.display.set_caption(self.caption_text)

        # 3. Blit the text using the rect
        screen.blit(self.text_surface, self.text_rect)
        self.start_btn.draw(screen)
        self.exit_btn.draw(screen)
        # screen.fill((33, 33, 33))

        # self.btn.draw(screen)
        # self.btn.hover(py.mouse.get_pos())

    def update(self):
        pass

    def event_handler(self, events):
        pass
