import pygame as pg
import numpy
import math
import pygame.gfxdraw as gfxdraw

class Block(pg.sprite.Sprite):

    # Constructor. Pass in the color of the block,
    # and its x and y position
    def __init__(self, color, width, height):
       # Call the parent class (Sprite) constructor
       pg.sprite.Sprite.__init__(self)

       # Create an image of the block, and fill it with a color.
       # This could also be an image loaded from the disk.
       self.image = pg.Surface([width, height])
       self.image.fill(color)

       # Fetch the rectangle object that has the dimensions of the image
       # Update the position of this object by setting the values of rect.x and rect.y
       self.rect = self.image.get_rect()



newsprite = Block("red", 30, 30)



pg.init()

screen = pg.display.set_mode((700, 700))


    
    
clock = pg.time.Clock()
running = True
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
       # print(screen.get_width())
        
    

    # RENDER YOUR GAME HERE
    screen.fill("green")
    # flip() the display to put your work on screen
   
    pg.display.flip()
    dt = clock.tick(60) / 1000 # limits FPS to 60
    
    

pg.quit()       