import pygame
import sys
import random
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
PLAYER_SIZE = 50
OBSTACLE_WIDTH = 50
OBSTACLE_HEIGHT = 50
OBSTACLE_SPEED = 5
GRAVITY = 0.5
JUMP_STRENGTH = 15
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mini Geometry Dash")
clock = pygame.time.Clock()
player_x = 100
player_y = SCREEN_HEIGHT - PLAYER_SIZE
player_vel_y = 0
on_ground = True
obstacles = []
SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_EVENT, 1500) 
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == SPAWN_EVENT:
            obstacle_y = SCREEN_HEIGHT - OBSTACLE_HEIGHT
            obstacles.append(pygame.Rect(SCREEN_WIDTH, obstacle_y, OBSTACLE_WIDTH, OBSTACLE_HEIGHT))
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and on_ground:
        player_vel_y = -JUMP_STRENGTH
        on_ground = False
    player_vel_y += GRAVITY
    player_y += player_vel_y
    if player_y >= SCREEN_HEIGHT - PLAYER_SIZE:
        player_y = SCREEN_HEIGHT - PLAYER_SIZE
        player_vel_y = 0
        on_ground = True
    for obs in obstacles:
        obs.x -= OBSTACLE_SPEED
    obstacles = [obs for obs in obstacles if obs.x + OBSTACLE_WIDTH > 0]
    player_rect = pygame.Rect(player_x, player_y, PLAYER_SIZE, PLAYER_SIZE)
    for obs in obstacles:
        if player_rect.colliderect(obs):
            print("Game Over!")
            pygame.quit()
            sys.exit()
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player_rect)
    for obs in obstacles:
        pygame.draw.rect(screen, RED, obs)

    pygame.display.flip()
    clock.tick(60)