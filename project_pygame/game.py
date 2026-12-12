
import pygame
import random

pygame.init()

# Screen setup
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Collector Game")

# Colours
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
YELLOW = (255, 200, 0)
BLACK = (0, 0, 0)

# Player
player = pygame.Rect(375, 275, 50, 50)
speed = 4

# Coin
coin = pygame.Rect(
    random.randint(20, 760),
    random.randint(20, 560),
    20, 20
)

# Score
score = 0
font = pygame.font.SysFont(None, 36)

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed
    if keys[pygame.K_UP]:
        player.y -= speed
    if keys[pygame.K_DOWN]:
        player.y += speed

    # Keep player inside screen
    player.clamp_ip(screen.get_rect())

    # Collect coin
    if player.colliderect(coin):
        score += 1

        coin.x = random.randint(20, 760)
        coin.y = random.randint(20, 560)

    # Draw screen
    screen.fill(WHITE)

    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.ellipse(screen, YELLOW, coin)

    # Display score
    score_text = font.render(
        "Score: " + str(score), True, BLACK
    )

    screen.blit(score_text, (20, 20))

    pygame.display.update()

    clock.tick(60)

pygame.quit()
