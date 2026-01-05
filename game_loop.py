from importlib.util import set_loader
from random import randrange
from point import point
import pygame
from Direction import Direction
import position

class game_loop:
    def __init__(self):
        self.reset()

    def reset(self):
        self.score=0
        self.score = 0
        self.velocity = 20
        width = 1000
        height = 800
        self.item_size:int  = 20
        self.pos = position.position(int(width/self.item_size), int(height/self.item_size))
        self.win = pygame.display.set_mode((width, height))
        self.candy_x:int
        self.candy_y:int
        self.generate_candy()
        self.steps:int = 0

    def run(self):
        pygame.init()
        pygame.display.set_caption("PythonSnake")
        
        run = True
        clock = pygame.time.Clock()
        
        while run:
            # pygame.time.delay(100)
            clock.tick(15)
            addOnePiece = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    self.pos.change_direction(event.key)

            if self.hit_candy():
                addOnePiece = True
                self.score += 1
                self.generate_candy()

            self.steps += 1
            if self.steps < 30:
                addOnePiece = True

            self.pos.move(addOnePiece)

            if self.collision():
                self.explode()
                run = self.end_screen()
                if run == False:
                    return
                self.reset()            
            
            self.draw() 
        
        return

    def hit_candy(self):
        return self.snake_x == self.candy_x and self.snake_y == self.candy_y

    def collision(self):
        if self.pos.x < 1 or self.pos.x >= self.pos.width -1:
            return True
        if self.pos.y < 1 or self.pos.y >= self.pos.height -1:
            return True
        for snake_point in self.pos.points[1:]:
            if self.snake_x == snake_point.x and self.snake_y == snake_point.y:
                return True
        return False
        
    def draw(self):
        self.win.fill((0, 0, 0))
        myfont = pygame.font.SysFont("monospace", 16)
        scoretext = myfont.render("Score {0}".format(self.score), 1, (255,255,255))
        self.win.blit(scoretext, (5, 10))
        self.draw_snake()
        self.draw_candy()
        self.draw_frame((0, 255, 0))
        pygame.display.update()

    def explode(self):
        self.win.fill((0, 0, 0))
        steps = 0
        while steps < 50:
            steps += 1
            pygame.time.delay(20)
            self.win.fill((0, 0, 0))
            color = (255, 0, 0)
            self.draw_frame(color)
            for p in self.pos.points:
                for dir in Direction:
                    x = p.x + steps * dir.x
                    y = p.y + steps * dir.y
                    pygame.draw.rect(self.win, color, pygame.Rect(x * self.velocity, y * self.velocity, self.item_size, self.item_size))

            pygame.display.update()

    def draw_snake(self):
        for point in self.pos.points:
            pygame.draw.rect(self.win, (255, 255, 0), pygame.Rect(point.x * self.velocity, point.y * self.velocity, self.item_size, self.item_size))

    def draw_frame(self, color):
        width = self.pos.width * self.item_size - 1
        height = self.pos.height * self.item_size - 1
        points = [(0, 0), (width, 0), (width, height), (0, height)]
        pygame.draw.lines(self.win, color, True, points, self.item_size * 2 - 1)

    def draw_candy(self):
        pygame.draw.circle(self.win, (255,255,255), (self.candy_x * self.item_size + self.item_size/2, self.candy_y * self.item_size + self.item_size/2), self.item_size/2)

    def snake_x(self):
        return self.pos.head.x

    def snake_y(self):
        return self.pos.head.y

    snake_x = property(snake_x)
    snake_y = property(snake_y)

    def generate_candy(self):
        self.candy_x:int = randrange(1, self.pos.width - 1)
        self.candy_y:int = randrange(1, self.pos.height - 1)

    def end_screen(self):
        run = True
        self.draw_frame((0, 255, 0))
        while run:
            pygame.time.delay(100)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.MOUSEBUTTONDOWN: # if the user hits the mouse button
                    return True
            
            # This will draw text displaying the score to the screen.      
            largeFont = pygame.font.SysFont('comicsans', 80) # creates a font object
            currentScore = largeFont.render('Game over - Score: '+ str(self.score),1,(255,255,255))
            self.win.blit(currentScore, (self.pos.width * self.item_size/2 - currentScore.get_width()/2, 240))
            pygame.display.update()