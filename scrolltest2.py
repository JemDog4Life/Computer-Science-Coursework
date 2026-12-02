import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
surf = pygame.Surface((300, 200))

# draw a grid
for x in range(0, 300, 20):
    pygame.draw.line(surf, (255, 255, 255), (x, 0), (x, 200))
for y in range(0, 200, 20):
    pygame.draw.line(surf, (255, 255, 255), (0, y), (300, y))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    surf.scroll(dx=-3, dy=0)  # scroll left
    screen.fill((0, 0, 0))
    screen.blit(surf, (50, 50))
    pygame.display.flip()