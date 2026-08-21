class Vector3:
    def __init__(self, x, y, z):
        self.Vector = [x, y, z]
    def __add__(self, other: "Vector3") -> "Vector3":
        Vec = self.Vector
        othVec = other.Vector
        return ([Vec[0] + othVec[0], Vec[1] + othVec[1], Vec[2] + othVec[2]])
    def __str__(self):
        Vec = self.Vector
        return f"{Vec[0]}, {Vec[1]}, {Vec[2]}"