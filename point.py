class point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def get_x(self):
        return self._x
    def set_x(self, value: int):
        self._x = value
    def get_y(self):
        return self._y
    def set_y(self, value: int):
        self._y = value
    
    x: int = property(get_x, set_x)
    y: int = property(get_y, set_y)
                    