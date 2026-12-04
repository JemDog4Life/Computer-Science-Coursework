import pygame as pg
import math
import pygame.gfxdraw as gfxdraw


class proto:
    def __init__(self):
        self.pos = pg.Vector2(350,350) # initialise the player's position at the middle of the display
        self.vel= pg.Vector2() # the velocity of the player
        self.acc= pg.Vector2() # the acceleration of the player
        self.radius = 30 # the player's radius
        self.plcol = "blue" # the player's colour
        self.l1_col = "black"
        self.l1_startpos = pg.Vector2(50, 450)
        self.l1_endpos = pg.Vector2(600, 450)
        self.l1_height = 100 
        self.jh = 50 # the player's jump height
        self.grav = 1.9 # the gravity
        self.grounded: bool # on solid ground?
        self.collided: bool # colliding with a surface?

        pass

    def char(self):
        pg.draw.circle(screen, self.plcol, self.pos, self.radius) # draw the player's character to the screen
        pass

    def phyics(self):
        self.acc.x = 0 # initialises x acceleration as 0
        self.acc.y = self.grav # vertical acceleration defaulted to gravity

        if pg.key.get_pressed()[pg.K_a]: #checks if 'a' key is being pressed
            self.acc.x += -1.5
        pass

        if pg.key.get_pressed()[pg.K_d]: #checks if 'd' key is being pressed
            self.acc.x += 1.5
        pass

        self.vel.x += self.acc.x - self.vel.x*0.1 # update velocity via acceleration (self.vel.x*0.1 acts as the friction)
        self.pos.x += self.vel.x # update position via velocity

        if self.pos.y + self.radius>= self.l1_startpos.y - self.l1_height/2: # checks if the character is sitting on top of the platform
            self.grounded = True # on solid ground
            self.collided = True # colliding with a surface
            self.acc.y = 0 # set y velocity and y acceleration to 0
            self.vel.y = 0
            self.pos.y = self.l1_startpos.y - self.l1_height/2 - self.radius # correction of y position
        else:
            self.grounded = False
            self.collided = False

        if pg.key.get_pressed()[pg.K_SPACE] and self.grounded: # check if space key is being pressed and the character is on solid ground 
            self.acc.y += -self.jh # accelerate in the air by the value of the jump height
            pass

        self.vel.y += self.acc.y - self.vel.y *0.1 # update velocity via acceleration (self.vel.y *0.1 acts as the air resistance)
        self.pos.y += self.vel.y # update position via velocity
 
    def ground(self):
        pg.draw.line(screen, self.l1_col, self.l1_startpos, self.l1_endpos, self.l1_height)
        # draw a thick line to the screen acting as a platform
        pass



    pass


pg.init() # initialise the pygame game
screen = pg.display.set_mode((640, 480)) # set the display with width 700 and height 700
    
clock = pg.time.Clock()
running = True # program is running
dt = 0 # the change in time
self = proto()
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # RENDER YOUR GAME HERE
    screen.fill("green")
    self.char()
    self.phyics()
    self.ground()
    # flip() the display to put your work on screen
  
    pg.display.flip()
    dt = clock.tick(60) / 1000 # limits FPS to 60
    
pg.quit()