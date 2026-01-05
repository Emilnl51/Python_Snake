from enum import Enum
class Direction(Enum):
    RIGHT = (0, 1, 0)
    DOWN = (1, 0, 1)
    LEFT = (2, -1, 0)
    UP = (3, 0, -1)

    def __new__(cls, index, x, y):
        member = object.__new__(cls)
        member._value_ = index
        member.x = x
        member.y = y
        return member
    
    def __int__(self):
        return self.value