import pygame as py

class Player:
    def __init__(self, icon, cord: tuple, screen):
        self.icon = py.image.load(icon)
        self.x = cord[1]
        self.y = cord[0]
        self.screen = screen
        self.key_down = False

    def draw(self):
        self.screen.blit(self.icon, (self.x, self.y))

    def event(self, e):
        if self.key_up(e) or self.key_down(e):
            if self.arrow(e):
                print("move")
                self.key_down = True
            if self.relased(e):
                print("stop")
                self.key_down = False
            self.move(e)
    
    def move(self, e):
        # while e.type != py.KEYUP:
        if e.key == py.K_LEFT:
            self.x -= 2
        elif e.key == py.K_RIGHT:
            self.x += 2

    def key_down(self, e) -> bool:
        return ((e.type == py.KEYDOWN and e.key == py.K_LEFT)
                or (e.type == py.KEYDOWN and e.key == py.K_RIGHT))

    def key_up(self, e) -> bool:
        return ((e.type == py.KEYUP and e.key == py.K_LEFT)
                or (e.type == py.KEYUP and e.key == py.K_RIGHT))