from typing import Tuple
import pygame as py
from src.screens.screen import Colors, Font


class Button:
    def __init__(self, coordinate: Tuple[int, int], text: str, w, h):
        self.text = text
        self.rect = py.Rect(0, 0, w, h)
        self.rect.center = coordinate
        self.reg_color = Colors.WHITE.value
        self.hover_color = Colors.WHITE.value
        self.current_color = self.reg_color
        self.is_hovered = False

        self.label= Font.S2.value.render(
            text,
            True,
            self.current_color
            )
        self.label_rect = self.label.get_rect(center=self.rect.center)

    def draw(self, screen):
        py.draw.rect(
            screen,
            self.current_color,
            self.rect,
            width=2,
            border_radius=8
        )
        screen.blit(self.label, self.label_rect)

    def update(self, dt = 1):
        target = self.hover_color if self.is_hovered else self.reg_color
    
    def hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        self.update()
    