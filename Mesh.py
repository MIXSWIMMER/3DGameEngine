from typing import Generator
from Ray import Ray2D
from Vector import Vector2D, Vector3D
import pygame as pg


class Mesh2D:
    def __init__(self):
        self.triangles = []
        self.visible = True

    def getTrianglesDots(self) -> Generator["Polygon2D", "Polygon2D", "Polygon2D"]:
        i = 0
        while i < len(self.triangles):

            yield [
                self.triangles[i].vertices[0],
                self.triangles[i].vertices[1],
                self.triangles[i].vertices[2]
            ]
            i+=1

    def render(self, surface: pg.Surface, color: pg.Color):
        if self.visible:
            for dots in self.getTrianglesDots():
                pg.draw.polygon(surface,
                                color,
                                [
                                    [dots[0].x, dots[0].y],
                                    [dots[1].x, dots[1].y],
                                    [dots[2].x, dots[2].y]
                                ])

class Polygon2D:
    def __init__(self, point1: Vector2D, point2: Vector2D, point3: Vector2D):
        self.vertices = [point1, point2, point3]


    def getSides(self) -> list[Vector3D, Vector3D, Vector3D]:
        return [
            self.vertices[1] - self.vertices[0],
            self.vertices[2] - self.vertices[1],
            self.vertices[0] - self.vertices[2]
        ]



class Polygon3D:
    def __init__(self, point1: Vector3D, point2: Vector3D, point3: Vector3D):
        self.vertices = [point1, point2, point3]

    def getNormal(self) -> Vector3D:
        return (self.vertices[1] - self.vertices[0]).vecMul(self.vertices[2] - self.vertices[0]).normalized()

    def getSides(self) -> list[Vector3D, Vector3D, Vector3D]:
        return [
            self.vertices[1] - self.vertices[0],
            self.vertices[2] - self.vertices[1],
            self.vertices[0] - self.vertices[2]
        ]



class Collider2D:
    def __init__(self, mesh: Mesh2D):
        self.edges = set()
        self.mesh = mesh

    # TODO
    def getEdges(self, surface: pg.Surface, color: pg.Color):
        for triangle in self.mesh.triangles:
            for i in range(3):
                pg.draw.line(surface, color, triangle.vertices[i].get(), (triangle.vertices[i] + triangle.getSides()[i]).get(), 2)


