import pygame
import random
import sys
import os
import time

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

pygame.init()
W, H = 480, 640
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Leaf Drift")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
GREEN = (50, 200, 50)
BLUE = (50, 50, 255)
BROWN = (139, 69, 19)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 48)
small_font = pygame.font.SysFont(None, 36)

def new_game():
    leaf = pygame.Rect(200, 500, 40, 40)
    drops = [pygame.Rect(random.randint(0, W-20), -40*i, 20, 20) for i in range(5)]
    branches = [pygame.Rect(random.randint(0, W-60), -100*i, 60, 15) for i in range(3)]
    score = 0
    return leaf, drops, branches, score

def main_menu():
    running = True
    while running:
        screen.fill(WHITE)

        title_text = font.render("Leaf Drift", True, BLACK)
        start_text = small_font.render("Нажми [SPACE], чтобы начать", True, BLACK)
        quit_text = small_font.render("Нажми [Q] или [ESC], чтобы выйти", True, BLACK)

        screen.blit(title_text, (W // 2 - title_text.get_width() // 2, H // 2 - 80))
        screen.blit(start_text, (W // 2 - start_text.get_width() // 2, H // 2))
        screen.blit(quit_text, (W // 2 - quit_text.get_width() // 2, H // 2 + 40))

        pygame.display.flip()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = False  # выходим из меню и запускаем игру
                elif event.key in (pygame.K_q, pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()

def game_loop():
    leaf, drops, branches, score = new_game()
    highscore = load_highscore()
    start_time = time.time()
    running = True
    game_over = False

    while running:
        screen.fill(WHITE)

        if not game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                leaf.x -= 5
            if keys[pygame.K_RIGHT]:
                leaf.x += 5

            if leaf.right < 0:
                leaf.left = W
            elif leaf.left > W:
                leaf.right = 0

            pygame.draw.ellipse(screen, GREEN, leaf)

            for drop in drops:
                drop.y += 3
                if drop.y > H:
                    drop.y = -40
                    drop.x = random.randint(0, W-20)
                if leaf.colliderect(drop):
                    score += 1
                    if score > highscore:
                        highscore = score
                        save_highscore(highscore)
                    drop.y = -40
                    drop.x = random.randint(0, W-20)
                pygame.draw.circle(screen, BLUE, drop.center, 10)

            for br in branches:
                br.y += 2
                if br.y > H:
                    br.y = -100
                    br.x = random.randint(0, W-60)
                pygame.draw.rect(screen, BROWN, br)
                if leaf.colliderect(br):
                    game_over = True

            text = font.render(f"Очки: {score}", True, BLACK)
            screen.blit(text, (10, 10))
            elapsed_time = int(time.time() - start_time)
            time_display = small_font.render(f"Время: {elapsed_time} сек", True, BLACK)
            screen.blit(time_display, (10, 50))

        else:
            over_text = font.render("Game Over", True, BLACK)
            score_text = small_font.render(f"Твои очки: {score}", True, BLACK)
            record_text = small_font.render(f"Рекорд: {highscore}", True, BLACK)
            info_text = small_font.render("R — Повтор   Q/ESC — Выход", True, BLACK)

            screen.blit(over_text, (W//2 - over_text.get_width()//2, H//2 - 80))
            screen.blit(score_text, (W//2 - score_text.get_width()//2, H//2 - 30))
            screen.blit(record_text, (W//2 - record_text.get_width()//2, H//2))
            screen.blit(info_text, (W//2 - info_text.get_width()//2, H//2 + 40))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    leaf, drops, branches, score = new_game()
                    game_over = False
                    start_time = time.time()
                elif event.key in (pygame.K_q, pygame.K_ESCAPE):
                    running = False

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main_menu()
    game_loop()
