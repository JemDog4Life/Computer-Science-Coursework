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
        self.indbmode = False # in debug mode?
        self.surf = pg.Surface((8000, 8000)) # the game's background
        pass

    def char(self):
        pg.draw.circle(self.surf, self.plcol, self.pos, self.radius) # draw the player's character to the screen
        pass

    def phyics(self):
        self.acc.x = 0 # initialises x acceleration as 0
        self.acc.y = self.grav # vertical acceleration defaulted to gravity
        self.l1_vert1 = pg.Vector2(self.l1_startpos.x, self.l1_startpos.y - self.l1_height/2)# positions of the platform's verticies
        self.l1_vert2 = pg.Vector2(self.l1_endpos.x, self.l1_endpos.y - self.l1_height/2)#
        self.l1_vert3 = pg.Vector2(self.l1_startpos.x, self.l1_startpos.y + self.l1_height/2)#
        self.l1_vert4 = pg.Vector2(self.l1_endpos.x, self.l1_endpos.y + self.l1_height/2)#       

        self.l1_m1 = (self.l1_vert2.y - self.l1_vert1.y)/(self.l1_vert2.x - self.l1_vert1.x) # calculation for gradient of top line
        self.l1_c1 = self.l1_vert1.y - self.l1_m1 * self.l1_vert1.x # calculation for y intercept of top line

        self.l1_mmid = (self.l1_endpos.y - self.l1_startpos.y)/(self.l1_endpos.x - self.l1_startpos.x) # calculation for gradient of middle line
        self.l1_cmid = self.l1_endpos.y - self.l1_m1 * self.l1_endpos.x # calculation for y intercept of middle line

        self.l1_m2 = (self.l1_vert4.y - self.l1_vert3.y)/(self.l1_vert4.x - self.l1_vert3.x) # calculation for gradient of bottom line
        self.l1_c2 = self.l1_vert3.y - self.l1_m2 * self.l1_vert3.x # calculation for y intercept of bottom line        
        


        if pg.key.get_pressed()[pg.K_a]: #checks if 'a' key is being pressed
            self.acc.x += -1.5
        pass

        if pg.key.get_pressed()[pg.K_d]: #checks if 'd' key is being pressed
            self.acc.x += 1.5
        pass

        self.vel.x += self.acc.x - self.vel.x*0.1 # update velocity via acceleration (self.vel.x*0.1 acts as the friction)
        self.pos.x += self.vel.x # update position via velocity

        if (self.pos.x * self.l1_mmid + self.l1_cmid >= self.pos.y + self.radius *1.5 >= self.pos.x * self.l1_m1 + self.l1_c1 
            and self.l1_startpos.x - self.radius/2 <= self.pos.x <= self.l1_endpos.x + self.radius/2): # checks if the character is sitting on top of the platform
            self.grounded = True # on solid ground
            self.collided = True # colliding with a surface
            self.acc.y = 0 # set y velocity and y acceleration to 0
            self.vel.y = 0
            self.pos.y = self.pos.x * self.l1_m1 + self.l1_c1 - self.radius # correction of y position
        else:
            self.grounded = False
            self.collided = False

        if (self.l1_startpos.y - self.l1_height/2 < self.pos.y < self.l1_startpos.y + self.l1_height/2 and 
             self.pos.x + self.radius > self.l1_startpos.x > self.pos.x): # check if character between the top and bottom of the platform and colliding with the left side of it
            self.collided = True # the character is colliding
            self.pos.x = self.l1_startpos.x - self.radius # correcting the character's x position
        else:
            self.collided = False

        if (self.l1_startpos.y - self.l1_height/2 < self.pos.y < self.l1_startpos.y + self.l1_height/2 and 
            self.pos.x - self.radius < self.l1_endpos.x < self.pos.x): # check if character between the top and bottom of the platform and colliding with the rightt side of it
            self.collided = True # the character is colliding
            self.pos.x = self.l1_endpos.x + self.radius # correcting the character's x position
        else:
            self.collided = False

        if(self.pos.x * self.l1_mmid + self.l1_cmid <= self.pos.y - self.radius <= self.pos.x * self.l1_m2 + self.l1_c2  
            and self.l1_startpos.x - self.radius/2 <= self.pos.x <= self.l1_endpos.x + self.radius/2): # checks if character is touching bottom of platform
            self.collided = True # colliding with a surface
            self.pos.y = self.pos.x * self.l1_m2 + self.l1_c2 + self.radius # correction of y position
        else:
            self.collided = False    

        if pg.key.get_pressed()[pg.K_SPACE] and self.grounded: # check if space key is being pressed and the character is on solid ground 
            self.acc.y += -self.jh # accelerate in the air by the value of the jump height
            pass

        self.vel.y += self.acc.y - self.vel.y *0.1 # update velocity via acceleration (self.vel.y *0.1 acts as the air resistance)
        self.pos.y += self.vel.y # update position via velocity

    def dbmode(self):

       # reset position  ||||||||
       #                 vvvvvvvv
       if pg.key.get_pressed()[pg.K_m]:
            self.pos.x = (self.l1_endpos.x - self.l1_startpos.x )/2 + self.l1_startpos.x
            self.pos.y = self.pos.x * self.l1_m1 + self.l1_c1 - self.radius
            print("Re-initialised position")
            pass

       print(str([self.pos.x, self.pos.y]))    # display position


       # change gravity ||||||||
       #                vvvvvvvv
       if pg.key.get_pressed()[pg.K_DOWN]:
           self.grav -= 0.1
           pass
           
       if pg.key.get_pressed()[pg.K_UP]:  
           self.grav += 0.1 
           pass
       
       print("Gravity = " + str(self.grav)) # display gravity

       # change jump height ||||||||
       #                    vvvvvvvv
       if pg.key.get_pressed()[pg.K_LEFT]:
           self.jh -= 1
           pass

       if pg.key.get_pressed()[pg.K_RIGHT]:
           self.jh += 1                                                    
           pass

       print("Jump height = " + str(self.jh))  # display jump height

       # change height of platform ||||||||
       #                           vvvvvvvv

       if pg.key.get_pressed()[pg.K_RCTRL]:    
           self.l1_height += 1                    
           pass                            

       if pg.key.get_pressed()[pg.K_LCTRL]:    
           self.l1_height -= 1                    
           pass 

       print("Line height = " + str(self.l1_height))   # display height of platform

       # change starting x position of platform ||||||||
       #                                        vvvvvvvv       

       if pg.key.get_pressed()[pg.K_RSHIFT]:
           self.l1_startpos.x += 1             
           pass                            
       
       if pg.key.get_pressed()[pg.K_LSHIFT]:                      
           self.l1_startpos.x -= 1             
           pass     
       
       # change ending x position of platform ||||||||
       #                                      vvvvvvvv       
        
       if pg.key.get_pressed()[pg.K_SLASH]:    
           self.l1_endpos.x += 1          
           pass                           
                                                                             
       if pg.key.get_pressed()[pg.K_BACKSLASH]:
           self.l1_endpos.x -= 1          
           pass          

       # close the game ||||||||
       #                vvvvvvvv       

       if pg.key.get_pressed()[pg.K_q]:
           pg.quit()
           pass  

       print("Line length = " + str(math.sqrt((self.l1_endpos.x - self.l1_startpos.x)**2 + (self.l1_endpos.y - self.l1_startpos.y)**2))) # display line length

       # change starting y position of platform ||||||||
       #                                        vvvvvvvv

       if pg.key.get_pressed()[pg.K_COMMA]:
           self.l1_startpos.y -= 1
           pass

       if pg.key.get_pressed()[pg.K_PERIOD]:
            self.l1_startpos.y += 1
            pass

       print("Line starting position = " + str(self.l1_startpos))       

       # change ending y position of platform ||||||||
       #                                  vvvvvvvv       
        
       if pg.key.get_pressed()[pg.K_RIGHTBRACKET]:
           self.l1_endpos.y += 1
           pass

       if pg.key.get_pressed()[pg.K_LEFTBRACKET]:
            self.l1_endpos.y -= 1
            pass

       # stop gravity ||||||||
       #              vvvvvvvv               

       if pg.key.get_pressed()[pg.K_z]:
           self.grav = 0.9999
           pass

       print("Line ending position = " + str(self.l1_endpos)) # display ending position of platform

       if pg.key.get_pressed()[pg.K_r]:
            self.pos.x = (self.l1_endpos.x - self.l1_startpos.x )/2 + self.l1_startpos.x
            self.pos.y = self.pos.x * self.l1_m1 + self.l1_c1 - self.radius
            self.l1_startpos = pg.Vector2(50, 450)
            self.l1_endpos = pg.Vector2(600, 450)   
            self.l1_height = 100
            self.grav = 1.9
            self.jh = 50         
            print("Re-initialised all attributes")

 
    def ground(self):
        pg.draw.line(self.surf, self.l1_col, self.l1_startpos, self.l1_endpos, self.l1_height)
        # draw a thick line to the screen acting as a platform

        self.l1_vert1 = pg.Vector2(self.l1_startpos.x, self.l1_startpos.y - self.l1_height/2)# positions of the platform's verticies
        self.l1_vert2 = pg.Vector2(self.l1_endpos.x, self.l1_endpos.y - self.l1_height/2)#
        self.l1_vert3 = pg.Vector2(self.l1_startpos.x, self.l1_startpos.y + self.l1_height/2)#
        self.l1_vert4 = pg.Vector2(self.l1_endpos.x, self.l1_endpos.y + self.l1_height/2)#

        self.l1_m1 = (self.l1_vert2.y - self.l1_vert1.y)/(self.l1_vert2.x - self.l1_vert1.x) # calculation for gradient
        self.l1_c1 = self.l1_vert1.y - self.l1_m1 * self.l1_vert1.x # calculation for y intercept

        if self.indbmode:
            # draw a circle at the centre of the platform
            pg.draw.circle(self.surf, "blue", 
            pg.Vector2([(self.l1_endpos.x - self.l1_startpos.x )/2 + self.l1_startpos.x, (self.l1_startpos.y - self.l1_endpos.y)/2 + self.l1_endpos.y]), 5) 
            pg.draw.circle(self.surf, "red", self.l1_vert1, 10)# draw a circle at the platform's vertices
            pg.draw.circle(self.surf, "red", self.l1_vert2, 10)#
            pg.draw.circle(self.surf, "red", self.l1_vert3, 10)#
            pg.draw.circle(self.surf, "red", self.l1_vert4, 10)#
            # draw a line between the player's position and the centre of the platform
            pg.draw.line(self.surf, "yellow", self.pos, 
            pg.Vector2([(self.l1_endpos.x - self.l1_startpos.x )/2 + self.l1_startpos.x, (self.l1_startpos.y - self.l1_endpos.y)/2 + self.l1_endpos.y]), 2)
            # draw a line between the player's position and the line that the top of the platform is on
            pg.draw.line(self.surf, "yellow", 
            pg.Vector2([(self.l1_endpos.x - self.l1_startpos.x )/2 + self.l1_startpos.x, (self.l1_startpos.y - self.l1_endpos.y)/2 + self.l1_endpos.y]),
            (self.pos.x, self.pos.x * self.l1_m1 + self.l1_c1), 2)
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
    self.surf.fill("cyan")
    self.char()
    self.phyics()
    self.ground()
    screen.blit(self.surf, (int(screen.get_width()/2 - self.pos.x),int(screen.get_height()/2 - self.pos.y)))
    # flip() the display to put your work on self.surf

    if pg.key.get_pressed()[pg.K_1]: # press 1 to activate debug mode
        self.indbmode = True
        pass

    if pg.key.get_pressed()[pg.K_0]: # press 0 to deactivate debug mode
        self.indbmode = False
        pass

    if self.indbmode:
        self.dbmode()
        pass    

 
    pg.display.flip()
    dt = clock.tick(60) / 1000 # limits FPS to 60
    
pg.quit()