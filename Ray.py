from Vector import *
import pygame as pg



class Ray2D:
    def __init__(self, start: Vector2D, direction: Vector2D, lenght: float):
        self.start = start
        self.end = start+(direction*lenght)
        self.dx = self.start.x + self.end.x
        self.dy = self.start.y + self.end.y

    def render(self, surface: pg.Surface, color: pg.Color):
        pg.draw.line(surface, color, self.start.get(), self.end.get())
