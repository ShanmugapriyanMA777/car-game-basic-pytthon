
import pygame, random
pygame.init()

WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)

ROAD_LEFT, ROAD_WIDTH = 100, 300
LANES = [125, 220, 315]

player_img = pygame.image.load("assets/player_car.png").convert_alpha()
enemy_imgs = [
    pygame.image.load("assets/enemy_red.png").convert_alpha(),
    pygame.image.load("assets/enemy_yellow.png").convert_alpha(),
    pygame.image.load("assets/enemy_purple.png").convert_alpha(),
]

player = pygame.Rect(LANES[1], 560, 60, 100)
enemies = []

for i in range(3):
    rect = pygame.Rect(random.choice(LANES), -200 * (i + 1), 60, 100)
    enemies.append(rect)

score = 0
speed = 6
offset = 0
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 8
    if keys[pygame.K_RIGHT]:
        player.x += 8

    player.x = max(ROAD_LEFT + 15, min(player.x, ROAD_LEFT + ROAD_WIDTH - 75))

    offset = (offset + speed) % 40

    screen.fill((60, 160, 60))
    pygame.draw.rect(screen, (130, 130, 130), (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT))

    for y in range(-40, HEIGHT, 40):
        pygame.draw.rect(screen, (255,255,255), (245, y + offset, 10, 20))

    screen.blit(player_img, (player.x, player.y))

    for i, enemy in enumerate(enemies):
        enemy.y += speed
        if enemy.y > HEIGHT:
            enemy.y = random.randint(-300, -100)
            enemy.x = random.choice(LANES)
            score += 1
            if score % 5 == 0:
                speed += 0.5

        if player.colliderect(enemy):
            txt = font.render("GAME OVER", True, (255,0,0))
            screen.blit(txt, (170, 320))
            pygame.display.flip()
            pygame.time.delay(2000)
            running = False

        screen.blit(enemy_imgs[i % len(enemy_imgs)], (enemy.x, enemy.y))

    txt = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(txt, (20, 20))

    pygame.display.update()

pygame.quit()
