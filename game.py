import pygame
import random
import sys

pygame.init()
WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Avoid Game")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
Blue = (0, 0, 255)
RED = (255, 0, 0)

player_WIDTH = 50
player_HEIGHT = 50
player_x = WIDTH // 2 - player_WIDTH // 2
player_y = HEIGHT - 80
player_speed = 7

enemy_WIDTH = 50
enemy_Height = 50
enemy_x = random.randint(0, WIDTH - enemy_WIDTH)
enemy_y = -enemy_Height
enemy_spped = 6
last_enemy_add_score = 0

score = 0

font = pygame.font.SysFont(None, 36)


def create_enemy():
    return{
        "x": random.randint(0, WIDTH-enemy_WIDTH),
        "y": random.randint(-300, -enemy_Height)
    }

enemies = [create_enemy()]

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= player_speed

    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    if player_x < 0:
        player_x = 0

    if player_x > WIDTH - player_WIDTH:
        player_x = WIDTH - player_WIDTH

    enemy_y += enemy_spped

    if enemy_y > HEIGHT:
        enemy_y = -enemy_Height
        enemy_x = random.randint(0, WIDTH - enemy_WIDTH)

        if score % 3 == 0:
            enemy_spped += 1

    player_rect = pygame.Rect(player_x, player_y, player_WIDTH, player_HEIGHT)

    for enemy in enemies:
        enemy["y"] += enemy_spped

        if enemy["y"] > HEIGHT:
            enemy["y"] = random.randint(-300, -enemy_Height)
            enemy["x"] = random.randint(0, WIDTH - enemy_WIDTH)
            score += 1

            if score % 3 == 0:
                enemy_spped += 1

    if score >= last_enemy_add_score + 10:
        enemies.append(create_enemy())
        last_enemy_add_score = score

    for enemy in enemies:
        enemy_rect = pygame.Rect(enemy["x"], enemy["y"], enemy_WIDTH, enemy_Height)

        if player_rect.colliderect(enemy_rect):
            print("게임 종료!")
            print("최종점수: ", score)
            running = False

    screen.fill(WHITE)

    pygame.draw.rect(screen, Blue, player_rect)

    for enemy in enemies:
        enemy_rect = pygame.Rect(enemy["x"], enemy["y"], enemy_WIDTH, enemy_Height)
        pygame.draw.rect(screen, RED, enemy_rect)

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 20))

    pygame.display.update()

pygame.quit()
sys.exit()
