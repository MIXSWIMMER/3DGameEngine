import math
from logging import error


class Vector2D:
    """
    Vector2D(x, y)
    """

    def __init__(self, x = 0., y = 0.):
        self.x = x
        self.y = y

    def __add__(self, other) -> "Vector2D":
        """
        Vector2D + Vector2D                             \n
        Vector2D + 0                                    \n
        Vector2D + 0.0                                  \n
        Vector2D + (0, 0)                               \n
        Vector2D + [0, 0]                               \n
        Vector2D + {"x": 0, "y": 0}                     \n
        """
        if isinstance(other, Vector2D):
            return Vector2D(self.x + other.x, self.y + other.y)
        elif isinstance(other, (int, float)):
            return Vector2D(self.x + other, self.y + other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 2:
                return Vector2D(self.x + other[0], self.y + other[1])
        elif isinstance(other, dict):
            if other["x"] and other["y"]:
                return Vector2D(self.x + other["x"], self.y + other["y"])
        else:
            error(
                f"Try add {type(other)} to Vector2D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for add: 'Vector2D' and '{type(other).__name__}'")
            )
            exit(0)

    def __sub__(self, other) -> "Vector2D":
        """
        Vector2D - Vector2D                             \n
        Vector2D - 0                                    \n
        Vector2D - 0.0                                  \n
        Vector2D - (0, 0)                               \n
        Vector2D - [0, 0]                               \n
        Vector2D - {"x": 0, "y": 0}                     \n
        """
        if isinstance(other, Vector2D):
            return Vector2D(self.x - other.x, self.y - other.y)
        elif isinstance(other, (int, float)):
            return Vector2D(self.x - other, self.y - other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 2:
                return Vector2D(self.x - other[0], self.y - other[1])
        elif isinstance(other, dict):
            if other["x"] and other["y"]:
                return Vector2D(self.x - other["x"], self.y - other["y"])
        else:
            error(
                f"Try sub {type(other)} from Vector2D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for sub: 'Vector2D' and '{type(other).__name__}'")
            )
            exit(0)

    def __mul__(self, other) -> "Vector2D":
        """
        Vector2D * Vector2D                             \n
        Vector2D * 0                                    \n
        Vector2D * 0.0                                  \n
        Vector2D * (0, 0)                               \n
        Vector2D * [0, 0]                               \n
        Vector2D * {"x": 0, "y": 0}                     \n
        """
        if isinstance(other, Vector2D):
            return Vector2D(self.x * other.x, self.y * other.y)
        elif isinstance(other, (int, float)):
            return Vector2D(self.x * other, self.y * other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 2:
                return Vector2D(self.x * other[0], self.y * other[1])
        elif isinstance(other, dict):
            if other["x"] and other["y"]:
                return Vector2D(self.x * other["x"], self.y * other["y"])
        else:
            error(
                f"Try mult {type(other)} and Vector2D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for mult: 'Vector2D' and '{type(other).__name__}'")
            )
            exit(0)

    def __truediv__(self, other) -> "Vector2D":
        """
        Vector2D / Vector2D                             \n
        Vector2D / 0                                    \n
        Vector2D / 0.0                                  \n
        Vector2D / (0, 0)                               \n
        Vector2D / [0, 0]                               \n
        Vector2D / {"x": 0, "y": 0}                     \n
        """
        if isinstance(other, Vector2D):
            return Vector2D(self.x / other.x, self.y / other.y)
        elif isinstance(other, (int, float)):
            return Vector2D(self.x / other, self.y / other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 2:
                return Vector2D(self.x / other[0], self.y / other[1])
        elif isinstance(other, dict):
            if other["x"] and other["y"]:
                return Vector2D(self.x / other["x"], self.y / other["y"])
        else:
            error(
                f"Try mult {type(other)} and Vector2D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for mult: 'Vector2D' and '{type(other).__name__}'")
            )
            exit(0)

    def __neg__(self) -> "Vector2D":
        return Vector2D(-self.x, -self.y)

    def __pow__(self, power, modulo=None) -> "Vector2D":
       return Vector2D(self.x ** power, self.y ** power)

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def get(self) -> tuple[2]:
        return self.x, self.y

    def set(self, x, y) -> None:
        self.x = x
        self.y = y

    def len(self) -> float:
        return math.sqrt(self.x**2 + self.y**2)

    def rotate(self, angle) -> None:
        angle *= math.pi/180
        x = self.x * math.cos(angle) - self.y * math.sin(angle)
        y = self.x * math.sin(angle) + self.y * math.cos(angle)
        self.x , self.y = x, y

    def rotateRad(self, angle) -> None:
        x = self.x * math.cos(-angle) - self.y * math.sin(-angle)
        y = self.x * math.sin(-angle) + self.y * math.cos(-angle)
        self.x , self.y = x, y

    def normalized(self) -> "Vector2D":
        l = self.len()
        return Vector2D(self.x/l, self.y/l)

    def normalize(self) -> None:
        return self.normalized()

class Vector3D:
    """
    Vector3D(x, y, z)
    """

    def __init__(self, x = 0., y = 0., z = 0.):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other) -> "Vector3D":
        """
        Vector3D + Vector2D                             \n
        Vector3D + Vector3D                             \n
        Vector3D + 0                                    \n
        Vector3D + 0.0                                  \n
        Vector3D + (0, 0, 0)                            \n
        Vector3D + [0, 0, 0]                            \n
        Vector3D + {"x": 0, "y": 0, "z":0}              \n
        """
        if isinstance(other, Vector2D):
            return Vector3D(self.x + other.x, self.y + other.y, self.z)
        elif isinstance(other, Vector3D):
            return Vector3D(self.x + other.x, self.y + other.y, self.z + other.y)
        elif isinstance(other, (int, float)):
            return Vector3D(self.x + other, self.y + other, self.z + other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 3:
                return Vector3D(self.x + other[0], self.y + other[1], self.z + other[2])
        elif isinstance(other, dict):
            if other["x"] and other["y"] and other["z"]:
                return Vector3D(self.x + other["x"], self.y + other["y"], self.z + other["z"])
        else:
            error(
                f"Try add {type(other)} to Vector3D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for add: 'Vector3D' and '{type(other).__name__}'")
            )
            exit(0)

    def __sub__(self, other) -> "Vector3D":
        """
        Vector3D - Vector2D                             \n
        Vector3D - Vector3D                             \n
        Vector3D - 0                                    \n
        Vector3D - 0.0                                  \n
        Vector3D - (0, 0, 0)                            \n
        Vector3D - [0, 0, 0]                            \n
        Vector3D - {"x": 0, "y": 0, "z":0}              \n
        """
        if isinstance(other, Vector2D):
            return Vector3D(self.x - other.x, self.y - other.y, self.z)
        elif isinstance(other, Vector3D):
            return Vector3D(self.x - other.x, self.y - other.y, self.z - other.y)
        elif isinstance(other, (int, float)):
            return Vector3D(self.x - other, self.y - other, self.z - other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 3:
                return Vector3D(self.x - other[0], self.y - other[1], self.z - other[2])
        elif isinstance(other, dict):
            if other["x"] and other["y"] and other["z"]:
                return Vector3D(self.x - other["x"], self.y - other["y"], self.z - other["z"])
        else:
            error(
                f"Try sub {type(other)} from Vector3D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for sub: 'Vector3D' and '{type(other).__name__}'")
            )
            exit(0)

    def __mul__(self, other) -> "Vector3D":
        """
        Vector3D * Vector2D                             \n
        Vector3D * Vector3D                             \n
        Vector3D * 0                                    \n
        Vector3D * 0.0                                  \n
        Vector3D * (0, 0, 0)                            \n
        Vector3D * [0, 0, 0]                            \n
        Vector3D * {"x": 0, "y": 0, "z":0}              \n
        """
        if isinstance(other, Vector2D):
            return Vector3D(self.x * other.x, self.y * other.y, self.z)
        elif isinstance(other, Vector3D):
            return Vector3D(self.x * other.x, self.y * other.y, self.z * other.y)
        elif isinstance(other, (int, float)):
            return Vector3D(self.x * other, self.y * other, self.z * other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 3:
                return Vector3D(self.x * other[0], self.y * other[1], self.z * other[2])
        elif isinstance(other, dict):
            if other["x"] and other["y"] and other["z"]:
                return Vector3D(self.x * other["x"], self.y * other["y"], self.z * other["z"])
        else:
            error(
                f"Try mult {type(other)} and Vector3D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for mult: 'Vector3D' and '{type(other).__name__}'")
            )
            exit(0)

    def __truediv__(self, other) -> "Vector3D":
        """
        Vector3D / Vector2D                             \n
        Vector3D / Vector3D                             \n
        Vector3D / 0                                    \n
        Vector3D / 0.0                                  \n
        Vector3D / (0, 0, 0)                            \n
        Vector3D / [0, 0, 0]                            \n
        Vector3D / {"x": 0, "y": 0, "z":0}              \n
        """
        if isinstance(other, Vector2D):
            return Vector3D(self.x / other.x, self.y / other.y, self.z)
        elif isinstance(other, Vector3D):
            return Vector3D(self.x / other.x, self.y / other.y, self.z / other.y)
        elif isinstance(other, (int, float)):
            return Vector3D(self.x / other, self.y / other, self.z / other)
        elif isinstance(other, (tuple, list)):
            if len(other) == 3:
                return Vector3D(self.x / other[0], self.y / other[1], self.z / other[2])
        elif isinstance(other, dict):
            if other["x"] and other["y"] and other["z"]:
                return Vector3D(self.x / other["x"], self.y / other["y"], self.z / other["z"])
        else:
            error(
                f"Try div {type(other)} and Vector3D",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for div: 'Vector3D' and '{type(other).__name__}'")
            )
            exit(0)

    def __neg__(self) -> "Vector3D":
        return Vector3D(-self.x, -self.y, -self.z)

    def __pow__(self, power, modulo=None) -> "Vector3D":
       return Vector3D(self.x ** power, self.y ** power, self.z ** power)

    def __str__(self) -> str:
        return f"({self.x}, {self.y}, {self.z})"

    def get(self) -> tuple[3]:
        """
        :return: (x, y, z)
        """
        return self.x, self.y, self.z

    def set(self, x, y, z) -> None:
        self.x = x
        self.y = y
        self.z = z

    def len(self) -> float:
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def rotate(self, angle:float, axis:int) -> None:
        """
        :param angle: angle to rotate
        :param axis: x = 0, y = 1, z = 2
        :return: None
        """

        c = math.cos(angle)
        s = math.sin(angle)

        if axis == 0:
            rot_matrix = [[1, 0, 0],
                          [0, c, -s],
                          [0, s, c]]
        elif axis == 1:
            rot_matrix = [[c, 0, s],
                          [0, 1, 0],
                          [-s, 0, c]]
        elif axis == 2:
            rot_matrix = [[c, -s, 0],
                          [s, c, 0],
                          [0, 0, 1]]
        else:
            error(
                f"Unsupported value",
                stack_info=True,
                stacklevel=2,
                exc_info=ValueError(f"Unsupported axis value = {axis}")
            )
            exit(0)

        coords = self.get()
        result = [sum(a * b for a, b in zip(row, coords)) for row in rot_matrix]
        self.x, self.y, self.z = result

    def normalized(self) -> "Vector3D":
        l = self.len()
        return Vector3D(self.x/l, self.y/l, self.z/l)

    def normalize(self) -> None:
        return self.normalized()

    def vecMul(self, other: "Vector3D") -> "Vector3D":
        """
        self.y * other.z - self.z - other.y,    \n
        self.z * other.x - self.x - other.z,    \n
        self.x * other.y - self.y - other.x

        :param other: Vector3D
        :return: Vector3D
        """
        if isinstance(other, Vector3D):
            return Vector3D(
                self.y * other.z - self.z - other.y,
                self.z * other.x - self.x - other.z,
                self.x * other.y - self.y - other.x
            )
        else:
            error(
                f"Try vector mult on {type(other)}",
                stack_info=True,
                stacklevel=2,
                exc_info=TypeError(f"Unsupported operand type(s) for vector mult: '{type(other).__name__}'")
            )
            exit(0)


if __name__ == "__main__":
    a = Vector3D(1, 1, 1)
    print(a)