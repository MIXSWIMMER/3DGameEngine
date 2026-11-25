from Vector import Vector3D


class ObjectsLoader:
    def __init__(self):
        pass
    def Load(self, path):
        Object = {
            "vertices" : [],
            "triangles": [],
        }
        with open(path, "r") as obj:
            i = 0
            while line := obj.read(i):

                line = line.split(" ")

                match line[0]:
                    case "v":
                        Object["vertices"].append(Vector3D(float(line[1]), float(line[2]), float(line[3])))
                    case "f":
                        for i in range(3):
                            line[i] = line[i].split("/")

                        Object["triangles"].append([line[0][0], line[1][0], line[2][0]])

                i+=1

            return Object

