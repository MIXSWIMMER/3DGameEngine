from typing import Callable
from typing import Iterable
from Vector import Vector2D, Vector3D


def Map(funk: Callable, iter: Iterable) -> list:
    return [funk(el) for el in iter]

def vector2DToList(vector: Vector2D) -> list:
    return [vector.x, vector.y]

def vector3DToList(vector: Vector3D) -> list:
    return [vector.x, vector.y, vector.z]
