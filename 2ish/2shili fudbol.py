import pygame
import sys
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60
BALL_RADIUS = 15
PLAYER_SPEED = 5
BALL_SPEED = 7
GOAL_WIDTH = 10
GOAL_HEIGHT = 150
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("2 O'yinchi Futbol")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
player1 = pygame.Rect(50, SCREEN_HEIGHT//2 - PLAYER_HEIGHT//2, PLAYER_WIDTH, PLAYER_HEIGHT)
player2 = pygame.Rect(SCREEN_WIDTH-50-PLAYER_WIDTH, SCREEN_HEIGHT//2 - PLAYER_HEIGHT//2, PLAYER_WIDTH, PLAYER_HEIGHT)
ball = pygame.Rect(SCREEN_WIDTH//2-BALL_RADIUS, SCREEN_HEIGHT//2-BALL_RADIUS, BALL_RADIUS*2, BALL_RADIUS*2)
ball_vel = [BALL_SPEED, BALL_SPEED]
score1 = 0
score2 = 0
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player1.y -= PLAYER_SPEED
    if keys[pygame.K_s]:
        player1.y += PLAYER_SPEED
    if keys[pygame.K_a]:
        player1.x -= PLAYER_SPEED
    if keys[pygame.K_d]:
        player1.x += PLAYER_SPEED
    if keys[pygame.K_UP]:
        player2.y -= PLAYER_SPEED
    if keys[pygame.K_DOWN]:
        player2.y += PLAYER_SPEED
    if keys[pygame.K_LEFT]:
        player2.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player2.x += PLAYER_SPEED
    for player in [player1, player2]:
        if player.top < 0: player.top = 0
        if player.bottom > SCREEN_HEIGHT: player.bottom = SCREEN_HEIGHT
        if player.left < 0: player.left = 0
        if player.right > SCREEN_WIDTH: player.right = SCREEN_WIDTH
    ball.x += ball_vel[0]
    ball.y += ball_vel[1]
    if ball.top < 0 or ball.bottom > SCREEN_HEIGHT:
        ball_vel[1] = -ball_vel[1]
    if ball.left < 0:
        score2 += 1
        ball.center = (SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
        ball_vel = [BALL_SPEED, BALL_SPEED]
    if ball.right > SCREEN_WIDTH:
        score1 += 1
        ball.center = (SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
        ball_vel = [-BALL_SPEED, BALL_SPEED]
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_vel[0] = -ball_vel[0]
    screen.fill(GREEN)
    pygame.draw.rect(screen, RED, player1)
    pygame.draw.rect(screen, BLUE, player2)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.rect(screen, BLACK, (0, SCREEN_HEIGHT//2 - GOAL_HEIGHT//2, GOAL_WIDTH, GOAL_HEIGHT))
    pygame.draw.rect(screen, BLACK, (SCREEN_WIDTH - GOAL_WIDTH, SCREEN_HEIGHT//2 - GOAL_HEIGHT//2, GOAL_WIDTH, GOAL_HEIGHT))
    score_text = font.render(f"{score1} : {score2}", True, WHITE)
    screen.blit(score_text, (SCREEN_WIDTH//2 - 50, 10))
    pygame.display.flip()
    clock.tick(60)