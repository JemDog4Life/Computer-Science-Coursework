import pygame as pg
import numpy
import math
import pygame.gfxdraw as gfxdraw
import pygame.mouse as mouse


class player:
    def __init__(self):
        self.vel = pg.Vector2([0, 0])
        self.initpos = pg.Vector2([350, 850])
        self.pos = self.initpos
        self.acc = pg.Vector2([0, 0])
        self.grounded = False
        self.horiacc = self.acc.x
        self.vertiacc = self.acc.y
        self.horivel = self.vel.x
        self.vertivel = self.vel.y
        self.horipos = self.pos.x
        self.vertipos = self.pos.y
        self.dir = self.acc = pg.Vector2([1, 0])
        self.dt = 0
        self.mass = 30
        self.l1_height = 100
        self.l1_initstartx = 200
        self.l1_initstarty = 1000
        self.l1_initendx = 700
        self.l1_initendy = 1000
        self.l1_startpos = pg.Vector2([self.l1_initstartx, self.l1_initstarty])
        self.l1_endpos = pg.Vector2([self.l1_initendx, self.l1_initendy])
        self.l1_col = 'black'
        self.l1_length = math.sqrt((self.l1_endpos.x - self.l1_startpos.x)**2 + (self.l1_endpos.y - self.l1_startpos.y)**2)
        self.l1_cent = 0
        self.l1_vert1 = 0
        self.l1_vert2 = 0
        self.l1_vert3 = 0
        self.l1_vert4 = 0
        self.l1_m1 = 0
        self.l1_c1 = 0
        self.l1_b1 = 0
        self.l1_m2 = 0
        self.l1_c2 = 0
        self.l1_b2 = 0
        self.l1_m3 = 0
        self.l1_c3 = 0
        self.l1_b3 = 0
        self.l1_m4 = 0
        self.l1_c4 = 0
        self.l1_b4 = 0     
        self.l1_mmid = 0
        self.l1_cmid = 0
        self.l1_bmid = 0
        self.initheight = 100
        self.l1_height = self.initheight
        self.l1_col = 'black'
        self.l1_length = math.sqrt((self.l1_endpos.x - self.l1_startpos.x)**2 + (self.l1_endpos.y - self.l1_startpos.y)**2)
        self.l1_cent = 0
        self.l1_vert1 = 0
        self.l1_vert2 = 0
        self.l1_vert3 = 0
        self.l1_vert4 = 0
#        self.l1_m1 = 0
#        self.l1_c1 = 0
#        self.l1_b1 = 0
#        self.l1_m2 = 0
#        self.l1_c2 = 0
#        self.l1_b2 = 0
#        self.l1_m3 = 0
#        self.l1_c3 = 0
#        self.l1_b3 = 0
#        self.l1_m4 = 0
#        self.l1_c4 = 0
#        self.l1_b4 = 0     
#        self.l1_mmid = 0
#        self.l1_cmid = 0
#        self.l1_bmid = 0           
        self.l2_height = 100
        self.l2_startpos = pg.Vector2([1000, 800])
        self.l2_endpos = pg.Vector2([1400, 800])
        self.l2_col = 'black'
        self.l2_length = math.sqrt((self.l2_endpos.x - self.l2_startpos.x)**2 + (self.l2_endpos.y - self.l2_startpos.y)**2)
 #       self.l2_cent = 0
 #       self.l2_vert1 = 0
 #       self.l2_vert2 = 0
 #       self.l2_vert3 = 0
 #       self.l2_vert4 = 0
 #       self.l2_m1 = 0
 #       self.l2_c1 = 0
 #       self.l2_b1 = 0
 #       self.l2_m2 = 0
 #       self.l2_c2 = 0
 #       self.l2_b2 = 0
 #       self.l2_m3 = 0
 #       self.l2_c3 = 0
 #       self.l2_b3 = 0
 #       self.l2_m4 = 0
 #       self.l2_c4 = 0
 #       self.l2_b4 = 0     
 #       self.l2_mmid = 0
 #       self.l2_cmid = 0
 #       self.l2_bmid = 0      
        self.l3_height = 100
        self.l3_startpos = pg.Vector2([1800, 600])
        self.l3_endpos = pg.Vector2([2500, 600])
        self.l3_col = 'black'
        self.l3_length = math.sqrt((self.l3_endpos.x - self.l3_startpos.x)**2 + (self.l3_endpos.y - self.l3_startpos.y)**2)
  #      self.l3_cent = 0
  #      self.l3_vert1 = 0
  #      self.l3_vert2 = 0
  #      self.l3_vert3 = 0
  #      self.l3_vert4 = 0
  #      self.l3_m1 = 0
  #      self.l3_c1 = 0
  #      self.l3_b1 = 0
  #      self.l3_m2 = 0
  #      self.l3_c2 = 0
  #      self.l3_b2 = 0
  #      self.l3_m3 = 0
  #      self.l3_c3 = 0
  #      self.l3_b3 = 0
  #      self.l3_m4 = 0
  #      self.l3_c4 = 0
  #      self.l3_b4 = 0     
  #      self.l3_mmid = 0
  #      self.l3_cmid = 0
  #      self.l3_bmid = 0        
        self.l4_height = 100
        self.l4_startpos = pg.Vector2([2200, 400])
        self.l4_endpos = pg.Vector2([3000, 400])
        self.l4_col = 'black'
        self.l4_length = math.sqrt((self.l4_endpos.x - self.l4_startpos.x)**2 + (self.l4_endpos.y - self.l4_startpos.y)**2)
   #     self.l4_cent = 0
   #     self.l4_vert1 = 0
   #     self.l4_vert2 = 0
   #     self.l4_vert3 = 0
   #     self.l4_vert4 = 0
   #     self.l4_m1 = 0
   #     self.l4_c1 = 0
   #     self.l4_b1 = 0
   #     self.l4_m2 = 0
   #     self.l4_c2 = 0
   #     self.l4_b2 = 0
   #     self.l4_m3 = 0
   #     self.l4_c3 = 0
   #     self.l4_b3 = 0
   #     self.l4_m4 = 0
   #     self.l4_c4 = 0
   #     self.l4_b4 = 0     
   #     self.l4_mmid = 0
   #     self.l4_cmid = 0
   #     self.l4_bmid = 0
        self.l5_height = 100
        self.l5_startpos = pg.Vector2([3700, 800])
        self.l5_endpos = pg.Vector2([4500, 800])
        self.l5_col = 'black'
        self.l5_length = math.sqrt((self.l5_endpos.x - self.l5_startpos.x)**2 + (self.l5_endpos.y - self.l5_startpos.y)**2)
    #    self.l5_cent = 0
    #    self.l5_vert1 = 0
    #    self.l5_vert2 = 0
    #    self.l5_vert3 = 0
    #    self.l5_vert4 = 0
    #    self.l5_m1 = 0
    #    self.l5_c1 = 0
    #    self.l5_b1 = 0
    #    self.l5_m2 = 0
    #    self.l5_c2 = 0
    #    self.l5_b2 = 0
    #    self.l5_m3 = 0
    #    self.l5_c3 = 0
    #    self.l5_b3 = 0
    #    self.l5_m4 = 0
    #    self.l5_c4 = 0
    #    self.l5_b4 = 0     
    #    self.l5_mmid = 0
    #    self.l5_cmid = 0
    #    self.l5_bmid = 0
        self.l6_height = 100
        self.l6_startpos = pg.Vector2([4900, 800])
        self.l6_endpos = pg.Vector2([5600, 600])
        self.l6_col = 'black'
        self.l6_length = math.sqrt((self.l6_endpos.x - self.l6_startpos.x)**2 + (self.l6_endpos.y - self.l6_startpos.y)**2)
     #   self.l6_cent = 0
     #   self.l6_vert1 = 0
     #   self.l6_vert2 = 0
     #   self.l6_vert3 = 0
     #   self.l6_vert4 = 0
     #   self.l6_m1 = 0
     #   self.l6_c1 = 0
     #   self.l6_b1 = 0
     #   self.l6_m2 = 0
     #   self.l6_c2 = 0
     #   self.l6_b2 = 0
     #   self.l6_m3 = 0
     #   self.l6_c3 = 0
     #   self.l6_b3 = 0
     #   self.l6_m4 = 0
     #   self.l6_c4 = 0
     #   self.l6_b4 = 0     
     #   self.l6_mmid = 0
     #   self.l6_cmid = 0
     #   self.l6_bmid = 0
        self.l7_height = 100
        self.l7_startpos = pg.Vector2([6000, 900])
        self.l7_endpos = pg.Vector2([6800, 900])
        self.l7_col = 'black'
        self.l7_length = math.sqrt((self.l7_endpos.x - self.l7_startpos.x)**2 + (self.l7_endpos.y - self.l7_startpos.y)**2)
      #  self.l7_cent = 0
      #  self.l7_vert1 = 0
      #  self.l7_vert2 = 0
      #  self.l7_vert3 = 0
      #  self.l7_vert4 = 0
      #  self.l7_m1 = 0
      #  self.l7_c1 = 0
      #  self.l7_b1 = 0
      #  self.l7_m2 = 0
      #  self.l7_c2 = 0
      #  self.l7_b2 = 0
      #  self.l7_m3 = 0
      #  self.l7_c3 = 0
      #  self.l7_b3 = 0
      #  self.l7_m4 = 0
      #  self.l7_c4 = 0
      #  self.l7_b4 = 0     
      #  self.l7_mmid = 0
      #  self.l7_cmid = 0
      #  self.l7_bmid = 0
        self.initradius = 30      
        self.radius = self.initradius
        self.dia = self.radius*2
        self.col = [0, 10, 255]
        self.width = 0
        self.initjh = -50
        self.jh = self.initjh
        self.initgrav = 2.3
        self.grav = self.initgrav
        self.onflipper = False
        self.onbumper = False
        self.gameover = False
        self.alive = True
        self.lifelost = False
        self.inpbmode = False
        self.in2dpfmode = True
        self.collided = False
        self.indbmode = False
        self.surf = pg.Surface(([8000, 8000]))
        self.surfcol = "cyan"
        self.deathzone = 2000
        self.bumpercentre = pg.Vector2(400, 700)
        self.bumperradius = 50
        pass

    def physics(self):                 
        self.dt = pg.time.get_ticks() * 10**-3                            
        self.horiacc = 0
        self.vertiacc = self.grav

       # self.collider( self.l1_startpos, self.l1_endpos, self.l1_height) 
       # self.collider(self.l2_startpos, self.l2_endpos, self.l2_height)
       # self.collider(self.l3_startpos, self.l3_endpos, self.l3_height)
       # self.collider(self.l4_startpos, self.l4_endpos, self.l4_height)
       # self.collider( self.l5_startpos, self.l5_endpos, self.l5_height)
       # self.collider(self.l6_startpos, self.l6_endpos, self.l6_height)
       # self.collider( self.l7_startpos, self.l7_endpos, self.l7_height)

                

     #   self.l1_vert1 = pg.Vector2([self.l1_startpos.x, self.l1_startpos.y - self.l1_height/2])
     #   self.l1_vert2 = pg.Vector2([self.l1_endpos.x, self.l1_endpos.y - self.l1_height/2])
     #   self.l1_vert3 = pg.Vector2([self.l1_startpos.x, self.l1_startpos.y + self.l1_height/2])
     #   self.l1_vert4 = pg.Vector2([self.l1_endpos.x, self.l1_endpos.y + self.l1_height/2])
     #   self.l1_cent = pg.Vector2([(self.l1_vert2.x - self.l1_vert1.x)/2, (self.l1_vert1.y - self.l1_height/2)])
     #   self.l1_m1 = (self.l1_vert2.y - self.l1_vert1.y)/(self.l1_vert2.x - self.l1_vert1.x)
     #   self.l1_c1 = self.l1_vert1.y - self.l1_m1 * self.l1_vert1.x
     #   self.l1_m2 = (self.l1_vert4.y - self.l1_vert3.y)/(self.l1_vert4.x - self.l1_vert3.x)
     #   self.l1_c2 = self.l1_vert3.y - self.l1_m2 * self.l1_vert3.x
     #   self.l1_mmid = (self.l1_endpos.y - self.l1_startpos.y)/(self.l1_endpos.x - self.l1_startpos.x)
     #   self.l1_cmid = self.l1_endpos.y - self.l1_mmid * self.l1_endpos.x

        self.platform(self.surf, self.l1_col, self.l1_startpos, self.l1_endpos, self.l1_height)
        self.platform(self.surf, self.l2_col, self.l2_startpos, self.l2_endpos, self.l2_height)
        self.platform(self.surf, self.l3_col, self.l3_startpos, self.l3_endpos, self.l3_height)
        self.platform(self.surf, self.l4_col, self.l4_startpos, self.l4_endpos, self.l4_height)
        self.platform(self.surf, self.l5_col, self.l5_startpos, self.l5_endpos, self.l5_height)
        self.platform(self.surf, self.l6_col, self.l6_startpos, self.l6_endpos, self.l6_height)
        self.platform(self.surf, self.l7_col, self.l7_startpos, self.l7_endpos, self.l7_height)
        self.platform(self.surf, "black", pg.Vector2(200, 1300), pg.Vector2(600, 1300), 100)
        self.bumper(self.surf, "green", self.bumpercentre, self.bumperradius, 0)
        #if pg.mouse.get_pressed()[0] and self.indbmode:
        #     self.platform(self.surf, "black", pg.Vector2((self.gtcrrmsps().x - 300), self.gtcrrmsps().y), pg.Vector2((self.gtcrrmsps().x + 300), self.gtcrrmsps().y), 100)   
        #     pass


        

        if pg.key.get_pressed()[pg.K_d]:

            self.horiacc += 1.5
            pass
    
        if pg.key.get_pressed()[pg.K_a]:                        
            self.horiacc += -1.5
            pass

        
        self.horivel += self.horiacc - self.horivel * 0.1
        self.horipos += self.horivel

     #   if self.l1_mmid * self.horipos + self.l1_cmid > self.vertipos + self.radius*1.5 > self.l1_m1 * self.horipos + self.l1_c1 and (self.l1_startpos.x - self.radius/2) < self.horipos < (self.l1_endpos.x + self.radius/2): 
     #    self.grounded = True
     #    self.vertipos = self.l1_m1 * self.horipos + self.l1_c1 - self.radius
     #    self.vertivel = 0
     #    self.collided = True
     #   else:
     #       self.grounded = False 
     #       self.collided = False
     #   pass       
#
     #   if self.l1_mmid * self.horipos + self.l1_cmid < self.vertipos - self.radius*1.5 < self.l1_m2 * self.horipos + self.l1_c2 and (self.l1_startpos.x - self.radius/2) < self.horipos < (self.l1_endpos.x + self.radius/2): 
     #    self.vertipos = self.l1_m2 * self.horipos + self.l1_c2 + self.radius*1.5
     #    self.collided = True
     #   else:
     #       self.collided = False 
     #   pass       
#
     #   if self.l1_m1 * self.horipos + self.l1_c1 <= self.vertipos <= self.l1_m2 * self.horipos + self.l1_c2 and (self.l1_endpos.x + self.radius) >= self.horipos >= self.l1_endpos.x:
     #       self.collided = True
     #       self.horipos = self.l1_endpos.x + self.radius
     #       pass
#
     #   if self.l1_m1 * self.horipos + self.l1_c1 <= self.vertipos <= self.l1_m2 * self.horipos + self.l1_c2 and (self.l1_startpos.x - self.radius) <= self.horipos <= self.l1_startpos.x:    
     #       self.collided = True
     #       self.horipos = self.l1_startpos.x - self.radius
     #       pass

        if pg.key.get_pressed()[pg.K_SPACE] and self.grounded:        
               self.vertiacc = self.jh                        
               pass                                           

        if self.vertipos + self.radius >= self.deathzone:
            self.horipos = self.l1_cent.x
            self.vertipos = self.horipos * self.l1_m1 + self.l1_c1 - self.radius
        
        self.vertivel += int(self.vertiacc - self.vertivel * 0.05)
        self.vertipos += int(self.vertivel)

    def rectcollider(self, startpos: pg.Vector2, endpos: pg.Vector2, height: float):
        vert1 = pg.Vector2([startpos.x, startpos.y - height/2])
        vert2 = pg.Vector2([endpos.x, endpos.y - height/2])
        vert3 = pg.Vector2([startpos.x, startpos.y + height/2])
        vert4 = pg.Vector2([endpos.x, endpos.y + height/2])
        m1 = (vert2.y - vert1.y)/(vert2.x - vert1.x)
        c1 = vert1.y - m1 * vert1.x
        m2 = (vert4.y - vert3.y)/(vert4.x - vert3.x)
        c2 = vert3.y - m2 * vert3.x
        mmid = (endpos.y - startpos.y)/(endpos.x - startpos.x)
        cmid = endpos.y - mmid * endpos.x



        if mmid * self.horipos + cmid >= (self.vertipos + self.radius*1.5) >= m1 * self.horipos + c1 and (startpos.x - self.radius/2) < self.horipos < (endpos.x + self.radius/2): 
         self.vertipos = m1 * self.horipos + c1 - self.radius
         self.vertivel = 0
         self.vertiacc = 0
         self.collided = True
         self.grounded = True
        else:
            self.collided = False
            self.grounded = False
        pass       

        if mmid * self.horipos + cmid < self.vertipos - self.radius < m2 * self.horipos + c2 and (startpos.x - self.radius/2) < self.horipos < (endpos.x + self.radius/2): 
         self.vertipos = m2 * self.horipos + c2 + self.radius
         self.collided = True
        else:
            self.collided = False 
        pass       

        if m1 * self.horipos + c1 <= self.vertipos <= m2 * self.horipos + c2 and self.horipos - self.radius  <= endpos.x <= self.horipos:
            self.collided = True
            self.horipos = endpos.x + self.radius
        else: 
            self.collided = False    
            pass

        if m1 * self.horipos + c1 <= self.vertipos <= m2 * self.horipos + c2 and self.horipos + self.radius>= startpos.x >= self.horipos:    
            self.collided = True
            self.horipos = startpos.x - self.radius
        else:
            self.collided = False    
            pass

        

        if pg.key.get_pressed()[pg.K_SPACE] and self.grounded:                                                                   
               self.vertiacc = self.jh                                                                                      
               pass                              
        
        pass         

    def circlecollider(self, centre: pg.Vector2, radius: float):
        if self.vertipos <= math.sqrt(radius**2 - (self.horipos - centre.x)**2):
            self.collided = True
            self.vertipos = math.sqrt(radius**2 - (self.horipos - centre.x)**2)
        else:
            self.collided = False
            pass
        return self.collided

    def bumper(self, surf: pg.Surface, col: pg.Color, centre: pg.Vector2, radius:float, width: float):
        pg.draw.circle(surf, col, centre, radius, width)
    #    self.circlecollider(centre, radius) ftyftuvtuf65f6
        pass                                                    
        
    def dbmode(self):
       self.dt = pg.time.get_ticks() * 10 ** -3
       if pg.key.get_pressed()[pg.K_m]:
            self.horipos = self.l1_cent.x
            self.vertipos = self.l1_m1 * self.horipos + self.l1_c1 - self.radius*1.5
            print("Re-initialised position")
            pass

       print(str([self.horipos, self.vertipos]))    
       
       if pg.key.get_pressed()[pg.K_DOWN]:
           self.grav -= 0.1
           pass
           
       if pg.key.get_pressed()[pg.K_UP]:  
           self.grav += 0.1 
           pass
       
       print("Gravity = " + str(self.grav))

       if pg.key.get_pressed()[pg.K_LEFT]:
           self.jh -= 1
           pass

       if pg.key.get_pressed()[pg.K_RIGHT]:
           self.jh += 1                                                    
           pass

       print("Jump height = " + str(self.jh))  

       if pg.key.get_pressed()[pg.K_RCTRL]:    
           self.l1_height += 1                    
           pass                            

       if pg.key.get_pressed()[pg.K_LCTRL]:    
           self.l1_height -= 1                    
           pass 

       print("Line height = " + str(self.l1_height))     

       if pg.key.get_pressed()[pg.K_RSHIFT]:
           self.l1_startpos.x += 1             
           pass                            
       
       if pg.key.get_pressed()[pg.K_LSHIFT]:                      
           self.l1_startpos.x -= 1             
           pass     
        
       if pg.key.get_pressed()[pg.K_SLASH]:    
           self.l1_endpos.x += 1          
           pass                           
                                                                             
       if pg.key.get_pressed()[pg.K_BACKSLASH]:
           self.l1_endpos.x -= 1          
           pass          

       if pg.key.get_pressed()[pg.K_q]:
           pg.quit()
           pass

       print("Line length = " + str(math.sqrt((self.l1_endpos.x - self.l1_startpos.x)**2 + (self.l1_endpos.y - self.l1_startpos.y)**2)))   

       if pg.key.get_pressed()[pg.K_COMMA]:
           self.l1_startpos.y -= 1
           pass

       if pg.key.get_pressed()[pg.K_PERIOD]:
            self.l1_startpos.y += 1
            pass

       print("Line starting position = " + str(self.l1_startpos))       

       if pg.key.get_pressed()[pg.K_RIGHTBRACKET]:
           self.l1_endpos.y += 1
           pass

       if pg.key.get_pressed()[pg.K_LEFTBRACKET]:
            self.l1_endpos.y -= 1
            pass

       print("Line ending position = " + str(self.l1_endpos))

       if pg.key.get_pressed()[pg.K_r]:
            self.horipos = self.initpos.x
            self.vertipos = self.l1_startpos.y - self.l1_height/2 - self.radius
            self.l1_startpos = pg.Vector2([self.l1_initstartx, self.l1_initstarty])
            self.l1_endpos = pg.Vector2([self.l1_initendx, self.l1_initendy])   
            self.l1_height = self.initheight
            self.grav = self.initgrav
            self.jh = self.initjh         
            print("Re-initialised all attributes")

       print(self.vertipos + self.radius*1.5 >= self.l1_m1 * self.horipos + self.l1_c1)    
                                        
    def char(self):
           pg.draw.circle(self.surf, self.col, [self.horipos, self.vertipos], self.radius, self.width)
           pass

    def platform(self, surf: pg.Surface, color: pg.Color, startpos: pg.Vector2, endpos: pg.Vector2, height: float):
         pg.draw.line(surf, color, startpos, endpos, height)
         self.rectcollider(startpos, endpos, height)
         pass       

    def gtcrrmsps(self):
        mousepos = pg.Vector2(mouse.get_pos()[0] + self.horipos - screen.get_width()/2, mouse.get_pos()[1] + self.vertipos - screen.get_height()/2)
        return mousepos
    
    def ground(self):
     #    pg.draw.line(self.surf, self.l1_col, self.l1_startpos, self.l1_endpos, self.l1_height)
     #    pg.draw.line(self.surf, self.l2_col, self.l2_startpos, self.l2_endpos, self.l2_height)
     #    pg.draw.line(self.surf, self.l3_col, self.l3_startpos, self.l3_endpos, self.l3_height)
     #    pg.draw.line(self.surf, self.l4_col, self.l4_startpos, self.l4_endpos, self.l4_height)
     #    pg.draw.line(self.surf, self.l5_col, self.l5_startpos, self.l5_endpos, self.l5_height)
     #    pg.draw.line(self.surf, self.l6_col, self.l6_startpos, self.l6_endpos, self.l6_height)
     #    pg.draw.line(self.surf, self.l7_col, self.l7_startpos, self.l7_endpos, self.l7_height)
       #  pg.draw.circle(self.surf, "red", self.gtcrrmsps(), 10)
         #pg.draw.circle(screen, "red", [mouse.get_pos()[0], mouse.get_pos()[1]], 10)
         self.platform(self.surf, self.l1_col, self.l1_startpos, self.l1_endpos, self.l1_height)
         self.platform(self.surf, self.l2_col, self.l2_startpos, self.l2_endpos, self.l2_height)
         self.platform(self.surf, self.l3_col, self.l3_startpos, self.l3_endpos, self.l3_height)
         self.platform(self.surf, self.l4_col, self.l4_startpos, self.l4_endpos, self.l4_height)
         self.platform(self.surf, self.l5_col, self.l5_startpos, self.l5_endpos, self.l5_height)
         self.platform(self.surf, self.l6_col, self.l6_startpos, self.l6_endpos, self.l6_height)
         self.platform(self.surf, self.l7_col, self.l7_startpos, self.l7_endpos, self.l7_height)
         self.platform(self.surf, "black", pg.Vector2(200, 1300), pg.Vector2(600, 1300), 100)
         gfxdraw.filled_trigon(self.surf, 100, 800, 300, 1000, 200, 750, [255, 0, 0])
         pg.draw.circle(self.surf, "red", pg.Vector2(150, 775), 56)

         pg.draw.line(self.surf, "red", [0, self.deathzone], [self.surf.get_width(), self.deathzone], 10)
         self.l1_vert1 = pg.Vector2([self.l1_startpos.x, self.l1_startpos.y - self.l1_height/2])
         self.l1_vert2 = pg.Vector2([self.l1_endpos.x, self.l1_endpos.y - self.l1_height/2])
         self.l1_vert3 = pg.Vector2([self.l1_startpos.x, self.l1_startpos.y + self.l1_height/2])
         self.l1_vert4 = pg.Vector2([self.l1_endpos.x, self.l1_endpos.y + self.l1_height/2])
         self.l1_cent = pg.Vector2([(self.l1_endpos.x - self.l1_startpos.x )/2 + self.l1_startpos.x, (self.l1_startpos.y - self.l1_endpos.y)/2 + self.l1_endpos.y])
         self.l1_m1 = (self.l1_vert2.y - self.l1_vert1.y)/(self.l1_vert2.x - self.l1_vert1.x)
         self.l1_c1 = self.l1_vert1.y - self.l1_m1 * self.l1_vert1.x

         if self.indbmode:
             pg.draw.circle(self.surf, "red", self.gtcrrmsps(), 10)
             pg.draw.circle(self.surf, 'red', self.l1_vert1, 10, 0)
             pg.draw.circle(self.surf, 'red', self.l1_vert2, 10, 0)
             pg.draw.circle(self.surf, 'red', self.l1_vert3, 10, 0)
             pg.draw.circle(self.surf, 'red', self.l1_vert4, 10, 0)
             pg.draw.circle(self.surf, 'blue', self.l1_cent, 5, 0)
             pg.draw.line(self.surf, 'yellow', [self.horipos, (self.vertipos + self.radius)], self.l1_cent, 2)
             # pg.draw.line(screen, 'yellow', [self.horipos, (self.vertipos + self.radius)], [self.horipos, self.l1_cent.y])
             # pg.draw.line(screen, 'yellow', [self.horipos, self.l1_cent.y], self.l1_cent)
             pg.draw.line(self.surf, 'yellow', self.l1_cent, [self.horipos, self.l1_m1 * self.horipos + self.l1_c1], 2)
             pg.draw.line(self.surf, 'yellow', self.l1_startpos, self.l1_endpos, 2)
             pg.draw.line(self.surf, "yellow", self.bumpercentre, [self.horipos, self.vertipos], 2)

             print("Vertex position 1 = " + str(self.l1_vert1))
             print("Vertex position 2 = " + str(self.l1_vert2))
             print("Vertex position 3 = " + str(self.l1_vert3))
             print("Vertex position 4 = " + str(self.l1_vert4))
             print( "y = " + str(-self.l1_m1) + "x + " + str(self.l1_c1))
             #if pg.mouse.get_pressed()[0]:
             #    self.platform(self.surf, "black", pg.Vector2((self.gtcrrmsps().x - 300), self.gtcrrmsps().y), pg.Vector2((self.gtcrrmsps().x + 300), self.gtcrrmsps().y), 100)   
             #    pass

         pass    
    pass
       
    pass


pg.init()

screen = pg.display.set_mode((1000, 700))
pg.display.set_caption("Pinball Adventure Prototype")
    
clock = pg.time.Clock()
running = True
dt = 0
plpos = pg.Vector2(screen.get_height()/2, screen.get_width() / 2)
self = player()
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
       # print(screen.get_width())
        
    

    # RENDER YOUR GAME HERE
    screen.fill("green")    
    self.surf.fill(self.surfcol)   
    # flip() the display to put your work on screen
    self.char()
    self.physics()
    self.ground()
    screen.blit(self.surf, [int(screen.get_width()/2 - self.horipos), int(screen.get_height()/2 - self.vertipos)])
    if pg.key.get_pressed()[pg.K_F5]:
        self.indbmode = True
        pass

    if self.indbmode == True:
        self.dbmode()
        pass

    if pg.key.get_pressed()[pg.K_F6]:
        self.indbmode = False
        pass


    pg.display.flip()
    dt = clock.tick(60) / 1000 # limits FPS to 60
    #print(mouse.get_pos())
    
    
pg.quit()