import pygame
import random

# Konfigurasi Layar & Game
WIDTH = 480
HEIGHT = 600
FPS = 60

# Definisi Warna (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Inisialisasi Pygame dan jendela game
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter (Shmup)")
clock = pygame.time.Clock()

# Grup Sprite
all_sprites = pygame.sprite.Group()

# Game Loop
running = True
while running:
    # Menjaga loop berjalan pada kecepatan FPS yang ditentukan
    clock.tick(FPS)

    # 1. Proses Input (Events)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update
    all_sprites.update()

    # 3. Render (Draw)
    screen.fill(BLACK)
    all_sprites.draw(screen)

    # Flip display setelah menggambar semua elemen
    pygame.display.flip()

pygame.quit()
