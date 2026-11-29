from Vector import Vector3D


class Camera:
    def __init__(self, position: Vector3D, fov: float, view_dir = Vector3D):
        self.pos = position
        self.fov = fov
        self.view_dir = view_dir
