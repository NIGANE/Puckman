import pygame as py

class Player:
    def __init__(self, icon, cord: tuple, screen):
        self.icon = py.image.load(icon)
        self.x = cord[1]
        self.y = cord[0]
        self.screen = screen
        self.x_change = 0

    def draw(self):
        self.screen.blit(self.icon, (self.x, self.y))

    def event_handler(self, e):
        if (e.type == py.KEYDOWN):
            if e.key == py.K_LEFT:
                self.x_change = -0.1
            if e.key == py.K_RIGHT:
                self.x_change = 0.1
    
    def move(self):
        self.x += self.x_change

    def key_down(self, e) -> bool:
        return ((e.type == py.KEYDOWN and e.key == py.K_LEFT)
                or (e.type == py.KEYDOWN and e.key == py.K_RIGHT))

    def key_up(self, e) -> bool:
        return ((e.type == py.KEYUP and e.key == py.K_LEFT)
                or (e.type == py.KEYUP and e.key == py.K_RIGHT))