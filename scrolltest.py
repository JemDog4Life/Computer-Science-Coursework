import pygame
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("pygame.Surface.scroll() Demo")

# Create a surface with a grid pattern
grid_surface = pygame.Surface((WIDTH, HEIGHT))
grid_surface.fill((0, 0, 0))  # Black background

# Draw a white grid
for x in range(0, WIDTH, 20):
    pygame.draw.line(grid_surface, (255, 255, 255), (x, 0), (x, HEIGHT))
for y in range(0, HEIGHT, 20):
    pygame.draw.line(grid_surface, (255, 255, 255), (0, y), (WIDTH, y))

clock = pygame.time.Clock()
dx = 2  # Horizontal scroll speed
dy = 0  # Vertical scroll speed

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Scroll the grid surface
    grid_surface.scroll(dx, dy)

    # Fill the newly exposed area (right side) with black
    pygame.draw.rect(grid_surface, (0, 0, 0), (WIDTH - dx, 0, dx, HEIGHT))

    # Blit to screen
    screen.blit(grid_surface, (0, 0))
    pygame.display.flip()
    clock.tick(60)