import pygame
import sys
pygame.init()
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Cristiano Ronaldo Pixel Art")
clock = pygame.time.Clock()
SKIN = (255, 224, 189)
HAIR = (50, 50, 50)
SHIRT = (255, 0, 0)
SHORTS = (255, 255, 255)
SHOES = (0, 0, 0)
BACKGROUND = (135, 206, 235)  
BALL = (255, 255, 0)
def draw_ronaldo(x, y):
    pygame.draw.rect(screen, SHIRT, (x+25, y+60, 50, 80)) 
    pygame.draw.rect(screen, SHORTS, (x+25, y+140, 50, 40))  
    pygame.draw.rect(screen, SHOES, (x+25, y+180, 20, 40))
    pygame.draw.rect(screen, SHOES, (x+55, y+180, 20, 40))
    pygame.draw.rect(screen, SKIN, (x+35, y+20, 30, 40))
    pygame.draw.rect(screen, HAIR, (x+35, y+10, 30, 15))
    pygame.draw.rect(screen, SKIN, (x, y+60, 25, 60))   
    pygame.draw.rect(screen, SKIN, (x+75, y+60, 25, 60)) 
    pygame.draw.circle(screen, BALL, (x+50, y+250), 15)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.fill(BACKGROUND)
    draw_ronaldo(150, 50)
    pygame.display.flip()
    clock.tick(60)