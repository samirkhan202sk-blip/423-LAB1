#task1
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random


bg_color = 0.0
increasing = True

rain_drops = []
rain_count = 100
rain_direction = 0

for _ in range(rain_count):
    x = random.randint(0, 500)
    y = random.randint(500, 700)
    rain_drops.append([x, y])

def rain(value):
    global rain_drops, rain_direction
    for drop in rain_drops:
        drop[1] -= 7 + rain_direction * 3
        drop[0] += rain_direction * 3

       
        if drop[0] < 0:
            drop[0] += 500
        elif drop[0] > 500:
            drop[0] -= 500


        if drop[1] < 0:
            drop[0] = random.uniform(0, 500)
            drop[1] = random.uniform(500, 1000)  

    glutPostRedisplay()
    glutTimerFunc(0,rain, 0)


def draw_rain():
    glLineWidth(2)  
    glBegin(GL_LINES)
    for i, drop in enumerate(rain_drops):
        if i % 2 == 0:
            glColor3f(1.0, 1.0, 1.0)  
        else:
            glColor3f(0.2, 0.6, 1.0) 

        glVertex2f(drop[0], drop[1])
        glVertex2f(drop[0] + rain_direction * 2, drop[1] + 15)
    glEnd()


def special_keys(key, x, y):
    global rain_direction
    if key == GLUT_KEY_LEFT:
        rain_direction = 1
    elif key == GLUT_KEY_RIGHT:
        rain_direction = -1


def update_background_color(value):
    global bg_color, increasing
    if increasing:
        bg_color =  bg_color +0.01
        if bg_color >= 1.0:
            bg_color = 1.0
            increasing = False
    else:
        bg_color = bg_color -0.01
        if bg_color <= 0.0:
            bg_color = 0.0
            increasing = True

    glutPostRedisplay()
    glutTimerFunc(40,update_background_color, 0)

def house():
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.7, 0.07)
    glVertex2f(0,0)
    glVertex2f(500,0)
    glVertex2f(500,250)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.07, 0.07)
    glVertex2f(0,250)
    glVertex2f(500,250)
    glVertex2f(0,0)
    glEnd()
    #HILL
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(0,250)
    glVertex2f(30,250)
    glVertex2f(15,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(30,250)
    glVertex2f(60,250)
    glVertex2f(45,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(60,250)
    glVertex2f(90,250)
    glVertex2f(75,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(90,250)
    glVertex2f(120,250)
    glVertex2f(105,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(400,250)
    glVertex2f(430,250)
    glVertex2f(415,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(430,250)
    glVertex2f(460,250) 
    glVertex2f(445,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(460,250)
    glVertex2f(490,250)     
    glVertex2f(475,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(490,250)
    glVertex2f(520,250)
    glVertex2f(505,300)
    glEnd()



    #HOUSE

    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.07, 0.07)
    glVertex2f(0,0)
    glVertex2f(500,0)
    glVertex2f(500,250)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(1,1,1)
    glVertex2f(100,100)
    glVertex2f(400,100)     
    glVertex2f(400,300)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(1,1,1)    
    glVertex2f(100,300)
    glVertex2f(400,300)     
    glVertex2f(100,100)
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(90,300)
    glVertex2f(410,300)
    glVertex2f(250,400) 
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(250,100)
    glVertex2f(300,100)
    glVertex2f(300,180) 
    glEnd()
    glBegin(GL_TRIANGLES)
    glColor3f(0.55, 0.27, 0.07)
    glVertex2f(250,180)
    glVertex2f(300,180)
    glVertex2f(250,100) 
    glEnd()
    glPointSize(40) 
    glBegin(GL_POINTS)
    glVertex2f(150, 200)
    glEnd()
    glPointSize(40) 
    glBegin(GL_POINTS)
    glVertex2f(350, 200)
    glEnd()
    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 1.0)
    glVertex2f(120, 200)
    glVertex2f(180, 200)
    glEnd()
    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 1.0)
    glVertex2f(320, 200)
    glVertex2f(380, 200)
    glEnd()


    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 1.0)
    glVertex2f(150, 150)
    glVertex2f(150, 250)
    glEnd()

    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 1.0)
    glVertex2f(350, 150)
    glVertex2f(350, 250)
    glEnd()

    glPointSize(10)
    glBegin(GL_POINTS)
    glColor3f(0,0,0)
    glVertex2f(260, 135)
    glEnd()


    




def iterate():
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0)
    glMatrixMode (GL_MODELVIEW)
    glLoadIdentity()

def showScreen():
    glClearColor(bg_color, bg_color, bg_color, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    glColor3f(1.0, 1.0, 0.0) 
    house()
    draw_rain()
    glutSwapBuffers()


glutInit()
glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
glutInitWindowSize(500,500)
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"OpenGL Coding Practice") 
glutDisplayFunc(showScreen)
glutTimerFunc(0, update_background_color, 0)
glutTimerFunc(0,rain, 0) 
glutSpecialFunc(special_keys)

glutMainLoop()


#task2

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

BOX_WIDTH, BOX_HEIGHT =500,500 #virtual box
WINDOW_WIDTH, WINDOW_HEIGHT =500,500
points=[]
speed=1
blinking=False
frozen=False
last_blink_time=time.time()  # blinking interval

class dot:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.dx = random.choice([-1,1])
        self.dy = random.choice([-1,1])
        self.color = [random.random(),random.random(),random.random()]
        self.visible=True #BLINKING




def iterate():
    glViewport(0,0,BOX_WIDTH,BOX_HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0,BOX_WIDTH,0.0,BOX_HEIGHT,0.0,1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()



def draw_points():
    glPointSize(3)
    for p in points:
        if p.visible:
            glBegin(GL_POINTS)
            glColor3f(random.random(),random.random(),random.random())
            glVertex2f(p.x, p.y)
            glEnd()

def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()

    
    global last_blink_time
    if not frozen:
      if blinking: 
     
        if time.time() - last_blink_time >=1 :
            for p in points:
              p.visible=not p.visible
            last_blink_time=time.time()

    draw_points()
    glutSwapBuffers()

def update(value):
    if not frozen:
        for p in points:
            p.x=p.x+p.dx*speed
            p.y=p.y+p.dy*speed

            
            if p.x <= 0 or p.x >=500:
                p.dx=p.dx*(-1)
            if p.y<=0 or p.y >=500:
                p.dy=p.dy*(-1)

    glutPostRedisplay()
    glutTimerFunc(16,update,0)

def mouse(button, state,x,y):
    global blinking

    if state !=GLUT_DOWN or frozen:
        return
    if x>500 or y>500:
        return 
    y = 500 - y

    if button==GLUT_RIGHT_BUTTON:
      if not frozen:  
        points.append(dot(x, y))
        
    elif button==GLUT_LEFT_BUTTON:
        blinking=not blinking
        for p in points:
            p.visible=True  


def keyboard(key,x,y):
    global frozen
    if key==b' ':
        frozen=not frozen

def specialInput(key,x,y):
    global speed
    if frozen:
        return
    else:
        if key==GLUT_KEY_UP:
            speed=speed + 1
        elif key==GLUT_KEY_DOWN:
            speed=max(1,speed -1)


glutInit()
glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
glutInitWindowPosition(0, 0)
glutCreateWindow(b"OpenGL Coding Practice")

glClearColor(0.0, 0.0, 0.0, 1.0)

# Attach callback functions
glutDisplayFunc(showScreen)
glutMouseFunc(mouse)
glutKeyboardFunc(keyboard)
glutSpecialFunc(specialInput)
glutTimerFunc(0, update, 0)

glutMainLoop()
