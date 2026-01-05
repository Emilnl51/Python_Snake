import point
from Direction import Direction
import pygame

class position:

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.points = []
        self.points.append(point.point(10, 10))
        self.direction = Direction.RIGHT

    def move(self, addOnePiece: bool):
        x = self.points[0].x + self.direction.x
        y = self.points[0].y + self.direction.y 
        x = x % self.width
        y = y % self.height
        new_piece: point = point.point(x, y)
        self.points.insert(0, new_piece)
        if not addOnePiece:
            del self.points[-1]
    
    def get_head(self):
        return self.points[0]
    
    head = property(get_head)
    
    def change_direction(self, key):
        if key == pygame.K_LEFT:
            self.direction = Direction((self.direction.value - 1) % 4)
        if key == pygame.K_RIGHT:
            self.direction = Direction((self.direction.value + 1) % 4)
    
    def get_x(self):
        return self.points[0].x

    def get_y(self):
        return self.points[0].y

    x = property(get_x)
    y = property(get_y)
