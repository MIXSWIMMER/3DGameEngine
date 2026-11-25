import math
import pygame as pg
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


square = Mesh2D()

vertices = [Vector2D(100, 100),
           Vector2D(200, 100),
           Vector2D(100, 200),
           Vector2D(200, 200)]

square.triangles = [
    Polygon2D(vertices[0], vertices[1], vertices[2]),
    Polygon2D(vertices[3], vertices[1], vertices[2])
]

collider = Collider2D(square)



while True:
    for event in pg.event.get():
        if event.type == pg.QUIT: pg.quit(); break

    keys = pg.key.get_pressed()

    pg.mouse.set_pos(250, 250)
    r = pg.mouse.get_rel()

    if keys[pg.K_ESCAPE]: pg.quit(); break

    # region move and rotate

    if keys[pg.K_s]: vel -= look.normalized()
    if keys[pg.K_w]: vel += look.normalized()
    vel.rotate(-90)
    if keys[pg.K_a]: vel -= look.normalized()
    if keys[pg.K_d]: vel += look.normalized()
    vel.rotate(90)



    look.rotate(r[0] * 0.2)
    look.normalize()
    # endregion



    vel.normalize() if vel.len() != 0 else 0
    vel *= 1.1

    p += vel

    vel -= vel * 0.25

    lookRay = Ray2D(p, look.normalized(), 200)

    square.render(sc, (255, 255, 255))
    collider.getEdges(sc, (255, 0, 0))
    lookRay.render(sc, (0, 0, 255))


    pg.draw.circle(sc, (255, 255, 255), p.get(), 10)





    pg.display.flip()
    sc.fill((0, 0, 0))
    clock.tick(60)

