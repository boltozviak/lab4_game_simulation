from array import array
import math

class Vector2d:
    typecode = "d"

    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)

    def __iter__(self):
        return (i for i in (self.x, self.y))
    
    # def __repr__(self):
    #     class_name = type(self).__name__
    #     return f""

    def __str__(self):
        return str(tuple(self))
    
    def __bool__(self):
        return bool(abs(self))

class Demo:
    @classmethod
    def klassmeth(*args):
        return args

    @staticmethod
    def statmeth(*args):
        return args
    
print(Demo.klassmeth("spam"))
print(Demo.statmeth("spam"))