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
            text = obj.read()
            text = text.split('\n')
            for line in text:
                line = line.split(' ')

                match line[0]:
                    case "v":
                        Object["vertices"].append(Vector3D(float(line[1]), float(line[2]), float(line[3])))
                    case "f":
                        for i in range(3):
                            line[i] = line[i].split("/")
                        Object["triangles"].append([int(line[1][0]), int(line[2][0]), int(line[3][0])])

                i+=1

            return Object


if __name__ == "__main__":
    a = ObjectsLoader()
    b = a.Load("D:\\pythonProjects\\3DGameEngine\\Objects\\cube.obj")
    for i in b['triangles']:
        print(i)

