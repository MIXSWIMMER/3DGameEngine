import math
import pygame as pg

from LoadObj import ObjectsLoader
from Vector import Vector3D, Vector2D
from Mesh import *
from utils import *
from Ray import *



WIDTH = 10
HEIGHT = 10

level = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]


sc = pg.display.set_mode((500, 500))
clock = pg.time.Clock()
pg.mouse.set_visible(False)

p = Vector2D(250, 250)
look = Vector2D(300, 300)
vel = Vector2D(0, 0)


cube = Mesh3D()
obj = ObjectsLoader.Load("D:\\pythonProjects\\3DGameEngine\\Objects\\cube.obj")

cube.polygons = [Polygon3D(
    Vector3D(obj["vertices"][t[0]-1]),
    Vector3D(obj["vertices"][t[1]-1]),
    Vector3D(obj["vertices"][t[2]-1])
) for t in obj["triangles"]]


while True:
    for event in pg.event.get():
        if event.type == pg.QUIT: pg.quit(); break





    pg.display.flip()
    sc.fill((0, 0, 0))
    clock.tick(60)

