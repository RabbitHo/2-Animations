
############################################### ANIMATION BOUNCING ###############################################
import pygame
pygame.init()
import random

WIDTH = 800
HEIGHT = 600

SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))

print()
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

clock = pygame.time.Clock()
ball_x = 1
ball_y = 1
x_bounce = 0
y_bounce = 0
running = True

while running == True:
    clock.tick(30)
    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            running = False

    def draw_circle():
        SCREEN.fill(BLACK)
        global ball_x, ball_y, x_bounce, y_bounce
        pygame.draw.circle(SCREEN, BLUE, (ball_x, ball_y), 50, 0)

        pygame.display.update()

        if ball_y <= 0:
            y_bounce = 0
        
        elif ball_y >= 600:
            y_bounce = 1
        
        if y_bounce == 1:
            ball_y -= 50
        
        elif y_bounce == 0:
            ball_y += 50
        
        if ball_x <= 0:
            x_bounce = 0
        
        elif ball_x >= 800:
            x_bounce = 1
        
        if x_bounce == 1:
            ball_x -= 50
        
        elif x_bounce == 0:
            ball_x += 50

    draw_circle()

pygame.quit()
exit()