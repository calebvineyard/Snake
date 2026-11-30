import pygame as pygame
import random
from pygame.locals import *

pygame.init()


class Snake:
    def __init__(self):
        self.body = [(10,10), (9, 10), (8, 10)]
        self.direction = "right"
        self.growing = False
    def grow(self):
        self.growing = True
    def move(self):
        head_x, head_y = self.body[0]
        if self.direction == "right":
            new_head = (head_x + 1, head_y)
        elif self.direction == "left":
            new_head = (head_x - 1, head_y)
        elif self.direction == "up":
            new_head = (head_x, head_y - 1)
        elif self.direction == "down":
            new_head = (head_x, head_y + 1)

        if self.growing == True:
            self.body.insert(0, new_head)
            self.growing = False
        else:
            self.body.insert(0, new_head)
            self.body.pop()

    def draw(self, screen):
        for x, y in self.body:
            pygame.draw.rect(screen, pygame.Color(80, 220, 120), (x*CELL_SIZE,y*CELL_SIZE,CELL_SIZE,CELL_SIZE))



class Fruit:
    def __init__(self):
        self.pos = (random.randint(0,29), random.randint(0,29))


    def draw(self, screen):
        x, y = self.pos
        pygame.draw.rect(screen, pygame.Color("Red"), (x*CELL_SIZE,y*CELL_SIZE,CELL_SIZE,CELL_SIZE ))

    def respawn(self, snake_body):
        new_pos = (random.randint(0, 29), random.randint(0, 29))
        while new_pos in snake_body:
            new_pos = (random.randint(0, 29), random.randint(0, 29))
        self.pos = new_pos







CELL_SIZE = 20
WIDTH=600
HEIGHT=600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
snake = Snake()
running = True
fruit = Fruit()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == KEYDOWN:
            match event.key:
                case pygame.K_UP:
                    if snake.direction != "down":
                        snake.direction = "up"
                case pygame.K_DOWN:
                    if snake.direction != "up":
                        snake.direction = "down"
                case pygame.K_LEFT:
                    if snake.direction != "right":
                        snake.direction = "left"
                case pygame.K_RIGHT:
                    if snake.direction != "left":
                        snake.direction = "right"

    snake.move()

    head_x, head_y = snake.body[0]

    if head_x < 0:
        running=False
    elif head_x > 29:
        running=False

    if head_y < 0:
        running=False
    elif head_y > 29:
        running=False

    snake.body[0] = (head_x, head_y)

    if snake.body[0] == fruit.pos:
        snake.grow()
        fruit.respawn(snake.body)

    if snake.body[0] in snake.body[1:]:
        running = False

    screen.fill(pygame.Color(20, 20, 20))
    fruit.draw(screen)
    snake.draw(screen)
    pygame.display.flip()
    clock.tick(12)
pygame.quit()

