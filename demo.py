import pygame as pg
import numpy
import math
import pygame.gfxdraw as gfxdraw
import pygame.mouse as mouse
import argparse
parser = argparse.ArgumentParser(description='Process some data.')
parser.add_argument("-o", "--options", type=int, default=0, help="if screen resolution should be low")
class proto:
    def __init__(self):
        self.vel = pg.Vector2([0, 0])
        self.initpos = pg.Vector2([350, 850])
        self.pos = self.initpos
        self.acc = pg.Vector2([0, 0])
        self.grounded = False
        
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
        self.bumperradius = 100
        self.flpprpnt1 = pg.Vector2(200, 800) 
        self.flpprpnt2 = pg.Vector2(300, 1000) 
        self.flpprpnt3 = pg.Vector2(300, 800)
        self.flpprclr = [255, 0, 0]
        self.flpprslnthgt = 1000
        pass

    def togglemode(self):
        if pg.key.get_pressed()[pg.K_p] and self.in2dpfmode:
            self.in2dpfmode = False
            self.inpbmode = True
            pass

        if pg.key.get_pressed()[pg.K_b] and self.inpbmode:
            self.inpbmode = False
            self.in2dpfmode = True
            pass    

        pass    

    def physics(self):                 
        self.dt = pg.time.get_ticks() * 10**-3                            
        self.acc.x = 0
        self.acc.y = self.grav
        self.togglemode()

       # if pg.key.get_pressed()[pg.K_p] and self.in2dpfmode:
       #     self.in2dpfmode = False
       #     self.inpbmode = True
       #     pass
#
       # if pg.key.get_pressed()[pg.K_l] and self.inpbmode:
       #     self.inpbmode = False
       #     self.in2dpfmode = True
       #     pass    

        #print(self.inpbmode)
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

        #if pg.mouse.get_pressed()[0] and self.indbmode:
        #     self.platform(self.surf, "black", pg.Vector2((self.gtcrrmsps().x - 300), self.gtcrrmsps().y), pg.Vector2((self.gtcrrmsps().x + 300), self.gtcrrmsps().y), 100)   
        #     pass


        if pg.key.get_pressed()[pg.K_d] and self.in2dpfmode:

            self.acc.x += 1.5
            pass
    
        if pg.key.get_pressed()[pg.K_a] and self.in2dpfmode:                        
            self.acc.x += -1.5
            pass

        
        self.vel.x += self.acc.x - self.vel.x * 0.1
        self.pos.x += self.vel.x

     #   if self.l1_mmid * self.pos.x + self.l1_cmid > self.pos.y + self.radius*1.5 > self.l1_m1 * self.pos.x + self.l1_c1 and (self.l1_startpos.x - self.radius/2) < self.pos.x < (self.l1_endpos.x + self.radius/2): 
     #    self.grounded = True
     #    self.pos.y = self.l1_m1 * self.pos.x + self.l1_c1 - self.radius
     #    self.vel.y = 0
     #    self.collided = True
     #   else:
     #       self.grounded = False 
     #       self.collided = False
     #   pass       
#
     #   if self.l1_mmid * self.pos.x + self.l1_cmid < self.pos.y - self.radius*1.5 < self.l1_m2 * self.pos.x + self.l1_c2 and (self.l1_startpos.x - self.radius/2) < self.pos.x < (self.l1_endpos.x + self.radius/2): 
     #    self.pos.y = self.l1_m2 * self.pos.x + self.l1_c2 + self.radius*1.5
     #    self.collided = True
     #   else:
     #       self.collided = False 
     #   pass       
#
     #   if self.l1_m1 * self.pos.x + self.l1_c1 <= self.pos.y <= self.l1_m2 * self.pos.x + self.l1_c2 and (self.l1_endpos.x + self.radius) >= self.pos.x >= self.l1_endpos.x:
     #       self.collided = True
     #       self.pos.x = self.l1_endpos.x + self.radius
     #       pass
#
     #   if self.l1_m1 * self.pos.x + self.l1_c1 <= self.pos.y <= self.l1_m2 * self.pos.x + self.l1_c2 and (self.l1_startpos.x - self.radius) <= self.pos.x <= self.l1_startpos.x:    
     #       self.collided = True
     #       self.pos.x = self.l1_startpos.x - self.radius
     #       pass

        if pg.key.get_pressed()[pg.K_SPACE] and self.grounded and self.in2dpfmode:        
               self.acc.y = self.jh                        
               pass                                           

        self.platform(self.surf, self.l1_col, self.l1_startpos, self.l1_endpos, self.l1_height)
        self.platform(self.surf, self.l2_col, self.l2_startpos, self.l2_endpos, self.l2_height)
        self.platform(self.surf, self.l3_col, self.l3_startpos, self.l3_endpos, self.l3_height)
        self.platform(self.surf, self.l4_col, self.l4_startpos, self.l4_endpos, self.l4_height)
        self.platform(self.surf, self.l5_col, self.l5_startpos, self.l5_endpos, self.l5_height)
        self.platform(self.surf, self.l6_col, self.l6_startpos, self.l6_endpos, self.l6_height)
        self.platform(self.surf, self.l7_col, self.l7_startpos, self.l7_endpos, self.l7_height)
        self.platform(self.surf, "black", pg.Vector2(200, 1300), pg.Vector2(600, 1300), 100)
        self.bumper(self.surf, "green", self.bumpercentre, self.bumperradius, 0)

        if self.pos.y + self.radius >= self.deathzone:
            self.pos.x = self.l1_cent.x
            self.pos.y = self.pos.x * self.l1_m1 + self.l1_c1 - self.radius
        
        self.vel.y += int(self.acc.y - self.vel.y * 0.05)
        self.pos.y += int(self.vel.y)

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



        if mmid * self.pos.x + cmid >= (self.pos.y + self.radius*1.5) >= m1 * self.pos.x + c1 and (startpos.x - self.radius/2) < self.pos.x < (endpos.x + self.radius/2): 
         self.pos.y = m1 * self.pos.x + c1 - self.radius
         self.vel.y = 0
         self.acc.y = 0
         self.collided = True
         self.grounded = True
        else:
            self.collided = False
            self.grounded = False
        pass       

        if mmid * self.pos.x + cmid < self.pos.y - self.radius < m2 * self.pos.x + c2 and (startpos.x - self.radius/2) < self.pos.x < (endpos.x + self.radius/2): 
         self.pos.y = m2 * self.pos.x + c2 + self.radius
         self.collided = True
        else:
            self.collided = False 
        pass       

        if m1 * self.pos.x + c1 <= self.pos.y <= m2 * self.pos.x + c2 and self.pos.x - self.radius  <= endpos.x <= self.pos.x:
            self.collided = True
            self.pos.x = endpos.x + self.radius
        else: 
            self.collided = False    
            pass

        if m1 * self.pos.x + c1 <= self.pos.y <= m2 * self.pos.x + c2 and self.pos.x + self.radius>= startpos.x >= self.pos.x:    
            self.collided = True
            self.pos.x = startpos.x - self.radius
        else:
            self.collided = False    
            pass

        

        if pg.key.get_pressed()[pg.K_SPACE] and self.grounded and self.in2dpfmode:                                                                   
               self.acc.y = self.jh                                                                                      
               pass                              
        
        pass         

    def circlecollider(self, centre: pg.Vector2, radius: float):
        if centre.distance_to(self.pos) <= radius + self.radius:
        #    self.collided = True
            dis = radius + self.radius - centre.distance_to(self.pos)
            self.pos += (self.pos - centre)/centre.distance_to(self.pos) * dis
            reflect = (self.vel - 2*(self.vel.dot((self.pos - centre).normalize()))*(self.pos - centre).normalize())
            if(reflect.length() < 50):
                self.vel = reflect.normalize() * 50
                #print("hi")
            else:
                self.vel = reflect
               # print("lo")
            
        return self.collided

    def bumper(self, surf: pg.Surface, col: pg.Color, centre: pg.Vector2, radius:float, width: float):
        pg.draw.circle(surf, col, centre, radius, width)
        self.circlecollider(centre, radius) 
        pass                                                    
        
    def dbmode(self):
       self.dt = pg.time.get_ticks() * 10 ** -3
       if pg.key.get_pressed()[pg.K_m]:
            self.pos.x = self.l1_cent.x
            self.pos.y = self.l1_m1 * self.pos.x + self.l1_c1 - self.radius*1.5
            print("Re-initialised position")
            pass

       print(str([self.pos.x, self.pos.y]))    
       
       if pg.key.get_pressed()[pg.K_DOWN] and self.in2dpfmode:
           self.grav -= 0.1
           pass
           
       if pg.key.get_pressed()[pg.K_UP] and self.in2dpfmode:  
           self.grav += 0.1 
           pass
       
       print("Gravity = " + str(self.grav))

       if pg.key.get_pressed()[pg.K_LEFT] and self.in2dpfmode:
           self.jh -= 1
           pass

       if pg.key.get_pressed()[pg.K_RIGHT] and self.in2dpfmode:
           self.jh += 1                                                    
           pass

       print("Jump height = " + str(self.jh))  

       if pg.key.get_pressed()[pg.K_RCTRL] and self.in2dpfmode:    
           self.l1_height += 1                    
           pass                            

       if pg.key.get_pressed()[pg.K_LCTRL] and self.in2dpfmode:    
           self.l1_height -= 1                    
           pass 

       print("Line height = " + str(self.l1_height))     

       if pg.key.get_pressed()[pg.K_RSHIFT] and self.in2dpfmode:
           self.l1_startpos.x += 1             
           pass                            
       
       if pg.key.get_pressed()[pg.K_LSHIFT] and self.in2dpfmode:                      
           self.l1_startpos.x -= 1             
           pass     
        
       if pg.key.get_pressed()[pg.K_SLASH] and self.in2dpfmode:    
           self.l1_endpos.x += 1          
           pass                           
                                                                             
       if pg.key.get_pressed()[pg.K_BACKSLASH] and self.in2dpfmode:
           self.l1_endpos.x -= 1          
           pass          

       if pg.key.get_pressed()[pg.K_q]:
           pg.quit()
           pass

       print("Line length = " + str(math.sqrt((self.l1_endpos.x - self.l1_startpos.x)**2 + (self.l1_endpos.y - self.l1_startpos.y)**2)))   

       if pg.key.get_pressed()[pg.K_COMMA] and self.in2dpfmode:
           self.l1_startpos.y -= 1
           pass

       if pg.key.get_pressed()[pg.K_PERIOD] and self.in2dpfmode:
            self.l1_startpos.y += 1
            pass

       print("Line starting position = " + str(self.l1_startpos))       

       if pg.key.get_pressed()[pg.K_RIGHTBRACKET] and self.in2dpfmode:
           self.l1_endpos.y += 1
           pass

       if pg.key.get_pressed()[pg.K_z] and self.in2dpfmode:
           self.grav = 0.9999
           pass

       if pg.key.get_pressed()[pg.K_LEFTBRACKET] and self.in2dpfmode:
            self.l1_endpos.y -= 1
            pass

       print("Line ending position = " + str(self.l1_endpos))

       if pg.key.get_pressed()[pg.K_r]:
            self.pos.x = self.l1_cent.x
            self.pos.y = self.l1_m1 * self.pos.x + self.l1_c1 - self.radius*1.5
            self.l1_startpos = pg.Vector2([self.l1_initstartx, self.l1_initstarty])
            self.l1_endpos = pg.Vector2([self.l1_initendx, self.l1_initendy])   
            self.l1_height = self.initheight
            self.grav = self.initgrav
            self.jh = self.initjh         
            self.flpprpnt1 = pg.Vector2(100, 800) 
            self.flpprpnt2 = pg.Vector2(300, 1000) 
            self.flpprpnt3 = pg.Vector2(200, 800)
            
            print("Re-initialised all attributes")

            

       #print(self.pos.y + self.radius*1.5 >= self.l1_m1 * self.pos.x + self.l1_c1)    
                                        
    def char(self):
           pg.draw.circle(self.surf, self.col, self.pos, self.radius, self.width)
           pass

    def platform(self, surf: pg.Surface, color: pg.Color, startpos: pg.Vector2, endpos: pg.Vector2, height: float):
         pg.draw.line(surf, color, startpos, endpos, height)
         self.rectcollider(startpos, endpos, height)
         pass       

    def flipper(self, surf:pg.Surface, triangpt1:pg.Vector2, triangpt2:pg.Vector2, triangpt3:pg.Vector2, col:pg.Color):
        
        pivot = pg.Vector2((triangpt3.x - triangpt1.x)/2+triangpt1.x, (triangpt3.y-triangpt1.y)/2+triangpt1.y)
        pivotradius = math.sqrt((triangpt3.x-triangpt1.x)**2 + (triangpt3.y-triangpt1.y)**2)/2
        flpprtp = pg.Vector2((triangpt1.distance_to()),())
       # print(pivotradius)

        if pg.key.get_pressed()[pg.K_SPACE] and self.inpbmode:
           #triangpt1 = triangpt1.rotate(-30)
           triangpt2 = triangpt2.rotate(-30)
           #triangpt3 = triangpt3.rotate(-30)
        pass


        
        gfxdraw.filled_trigon(surf, int(triangpt1.x), int(triangpt1.y), int(triangpt2.x),
                              int(triangpt2.y), int(triangpt3.x), int(triangpt3.y), col)
        pg.draw.circle(surf, col, pivot, pivotradius)

        if self.indbmode:
            if pg.key.get_pressed()[pg.K_LEFT] and self.inpbmode:
                triangpt1.x -= 1
                pass

            if pg.key.get_pressed()[pg.K_RIGHT] and self.inpbmode:
                triangpt1.x += 1
                pass

            if pg.key.get_pressed()[pg.K_UP] and self.inpbmode:
                triangpt1.y -= 1
                pass

            if pg.key.get_pressed()[pg.K_DOWN] and self.inpbmode:
                triangpt1.y += 1
                pass    

            if pg.key.get_pressed()[pg.K_COMMA] and self.inpbmode:
                triangpt2.x -= 1
                pass

            if pg.key.get_pressed()[pg.K_PERIOD] and self.inpbmode:
                triangpt2.x += 1

            if pg.key.get_pressed()[pg.K_SLASH] and self.inpbmode:
                triangpt2.y -= 1
                pass

            if pg.key.get_pressed()[pg.K_RSHIFT] and self.inpbmode:
                triangpt2.y += 1
                pass

            if pg.key.get_pressed()[pg.K_SEMICOLON] and self.inpbmode:
                triangpt3.x -= 1
                pass

            if pg.key.get_pressed()[pg.K_QUOTE] and self.inpbmode:
                triangpt3.x += 1
                pass

            if pg.key.get_pressed()[pg.K_LEFTBRACKET] and self.inpbmode:
                triangpt3.y -= 1
                pass

            if pg.key.get_pressed()[pg.K_RIGHTBRACKET] and self.inpbmode:
                triangpt3.y += 1
                pass    

            pg.draw.circle(self.surf, "blue", pivot, 5)
            pg.draw.line(self.surf, "yellow", pivot, (triangpt3.x, triangpt3.y), 2)
            pg.draw.line(self.surf, "pink", pivot, (triangpt1.x, triangpt1.y), 2)
            pg.draw.line(self.surf, "green", pivot, (triangpt2.x, triangpt2.y), 2)
            
        pass     

        print(triangpt2.rotate(10))

        pass

    def flipper2(self, surf:pg.Surface, triangpt1:pg.Vector2, slnthght:float, 
                 triangpt3:pg.Vector2, col:pg.Color):
        
        pivot = pg.Vector2((triangpt3.x - triangpt1.x)/2+triangpt1.x, (triangpt3.y-triangpt1.y)/2+triangpt1.y)
        pivotradius = math.sqrt((triangpt3.x-triangpt1.x)**2 + (triangpt3.y-triangpt1.y)**2)/2
        flpprtp = pg.Vector2(((triangpt3.x - triangpt1.x)/2),(math.sqrt(slnthght**2 - (triangpt1.distance_to(pivot)**2))))
        print(triangpt1, triangpt3, flpprtp)
       # print(pivotradius)

        lp1 = pg.Vector2([350, 850])
        lp2 = pg.Vector2([600, 1000])
        FLPPRDSTNTN = pg.Vector2(flpprtp.x, flpprtp.y - 500)

        if pg.key.get_pressed()[pg.K_SPACE] and self.inpbmode:
           #triangpt1 = triangpt1.rotate(-30)
           flpprtp = FLPPRDSTNTN
           #triangpt3 = triangpt3.rotate(-30)
           #lp2 = lp2.rotate_rad(lp2.angle_to((-FLPPRDSTNTN.x,-FLPPRDSTNTN.y)))
           #lp2 = FLPPRDSTNTN
        pass

        pg.draw.line(self.surf, 'yellow', lp1, lp2, 5)
        pg.draw.circle(self.surf, 'blue', FLPPRDSTNTN, 5)
        
        gfxdraw.filled_trigon(surf, int(triangpt1.x), int(triangpt1.y), int(flpprtp.x),
                              int(flpprtp.y), int(triangpt3.x), int(triangpt3.y), col)
        pg.draw.circle(surf, col, pivot, pivotradius)

        if self.indbmode:
            if pg.key.get_pressed()[pg.K_LEFT] and self.inpbmode:
                triangpt1.x -= 1
                pass

            if pg.key.get_pressed()[pg.K_RIGHT] and self.inpbmode:
                triangpt1.x += 1
                pass

            if pg.key.get_pressed()[pg.K_UP] and self.inpbmode:
                triangpt1.y -= 1
                pass

            if pg.key.get_pressed()[pg.K_DOWN] and self.inpbmode:
                triangpt1.y += 1
                pass    

            if pg.key.get_pressed()[pg.K_COMMA] and self.inpbmode:
                flpprtp.x -= 1
                pass

            if pg.key.get_pressed()[pg.K_PERIOD] and self.inpbmode:
                flpprtp.x += 1

            if pg.key.get_pressed()[pg.K_SLASH] and self.inpbmode:
                flpprtp.y -= 1
                pass

            if pg.key.get_pressed()[pg.K_RSHIFT] and self.inpbmode:
                flpprtp.y += 1
                pass

            if pg.key.get_pressed()[pg.K_SEMICOLON] and self.inpbmode:
                triangpt3.x -= 1
                pass

            if pg.key.get_pressed()[pg.K_QUOTE] and self.inpbmode:
                triangpt3.x += 1
                pass

            if pg.key.get_pressed()[pg.K_LEFTBRACKET] and self.inpbmode:
                triangpt3.y -= 1
                pass

            if pg.key.get_pressed()[pg.K_RIGHTBRACKET] and self.inpbmode:
                triangpt3.y += 1
                pass    

            pg.draw.circle(self.surf, "blue", pivot, 5)
            pg.draw.line(self.surf, "yellow", pivot, (triangpt3.x, triangpt3.y), 2)
            pg.draw.line(self.surf, "pink", pivot, (triangpt1.x, triangpt1.y), 2)
            pg.draw.line(self.surf, "green", pivot, (flpprtp.x, flpprtp.y), 2)
            
        pass     

        #print(triangpt2.rotate(10))

        pass

    
    def gtcrrmsps(self):
        mousepos = pg.Vector2(mouse.get_pos()[0] + self.pos.x - screen.get_width()/2, mouse.get_pos()[1] + self.pos.y - screen.get_height()/2)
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
         #gfxdraw.filled_trigon(self.surf, 100, 800, 300, 1000, 200, 750, [255, 0, 0])
         #pg.draw.circle(self.surf, "red", pg.Vector2(150, 775), 56)
         #self.flipper(self.surf, self.flpprpnt1, self.flpprpnt2, self.flpprpnt3, self.flpprclr)
         self.flipper2(self.surf, self.flpprpnt1, self.flpprslnthgt, self.flpprpnt3, self.flpprclr)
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
             pg.draw.line(self.surf, 'yellow', [self.pos.x, (self.pos.y + self.radius)], self.l1_cent, 2)
             # pg.draw.line(screen, 'yellow', [self.pos.x, (self.pos.y + self.radius)], [self.pos.x, self.l1_cent.y])
             # pg.draw.line(screen, 'yellow', [self.pos.x, self.l1_cent.y], self.l1_cent)
             pg.draw.line(self.surf, 'yellow', self.l1_cent, [self.pos.x, self.l1_m1 * self.pos.x + self.l1_c1], 2)
             pg.draw.line(self.surf, 'yellow', self.l1_startpos, self.l1_endpos, 2)
             if (self.pos.x - self.bumpercentre.x)**2 + (self.pos.y - self.bumpercentre.y)**2 <= (self.bumperradius + self.radius)**2: 
                 pg.draw.line(self.surf, "yellow", self.bumpercentre, [self.pos.x, self.pos.y], 2)
             else: pg.draw.line(self.surf, "red", self.bumpercentre, [self.pos.x, self.pos.y], 2)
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
self = proto()
screen = pg.display.set_mode((1000, 700))
if parser.parse_args().options == 1 :
    screen = pg.display.set_mode((640, 480))
    self.surf = pg.Surface((8000,2000))
pg.display.set_caption("Pinball Adventure Prototype")
    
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
    self.surf.fill(self.surfcol)   
    # flip() the display to put your work on screen
    self.physics()
    self.ground()
    self.char()
    screen.blit(self.surf, [int(screen.get_width()/2 - self.pos.x), int(screen.get_height()/2 - self.pos.y)])
    if pg.key.get_pressed()[pg.K_1]:
        self.indbmode = True
        pass

    if self.indbmode == True:
        self.dbmode()
        pass

    if pg.key.get_pressed()[pg.K_0]:
        self.indbmode = False
        pass


    pg.display.flip()
    dt = clock.tick(60) / 1000 # limits FPS to 60
    #print(mouse.get_pos())
    
    
pg.quit()