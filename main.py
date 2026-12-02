import pygame as pg 
import pygame.gfxdraw as gfxdraw
import re
import numpy
import io
import pickle
import math
import player
import player2



def draw():    
    plpos = pg.Vector2(screen.get_height()/2, screen.get_width() / 2)
    pg.draw.circle(screen, "red", plpos, 30, 0) 
    
    #pg.draw.line(screen, [255, 0, 0], pg.Vector2(0, 700), pg.Vector2(700, 0), 5)    
   



pg.init()

screen = pg.display.set_mode((700, 700))


    
    
clock = pg.time.Clock()
running = True
dt = 0
plpos = pg.Vector2(screen.get_height()/2, screen.get_width() / 2)
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
       # print(screen.get_width())
        
        

    # RENDER YOUR GAME HERE
    screen.fill("green")
    pg.draw.circle(screen, "red", plpos, 30, 0)
    if pg.key.get_pressed()[pg.K_d]:
            plpos.x += 300 * dt        
    if pg.key.get_pressed()[pg.K_a]:
            plpos.x -= 300 * dt
    # flip() the display to put your work on screen
   
    pg.display.flip()
    dt = clock.tick(60) / 1000 # limits FPS to 60
    
    

pg.quit()