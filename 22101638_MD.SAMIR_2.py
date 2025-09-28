from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random


windowWidth, windowHeight = 500, 500

catcherX = windowWidth // 2
diamondX = random.randint(50, windowWidth - 50)
diamondY = windowHeight - 10
diamondColor = (random.random(), random.random(), random.random())
score = 0
paused = False
diamondSpeed = 5
gameOver = False

catcherVelocity = 0
catcherSpeed = 5


def findZone(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    absDx = abs(dx)
    absDy = abs(dy)
    if absDx >= absDy:
        if dx >= 0 and dy >= 0:
            return 0
        elif dx >= 0 and dy < 0:
            return 7
        elif dx < 0 and dy >= 0:
            return 3
        else:
            return 4
    else:
        if dx >= 0 and dy >= 0:
            return 1
        elif dx >= 0 and dy < 0:
            return 6
        elif dx < 0 and dy >= 0:
            return 2
        else:
            return 5

def toZone0(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return y, -x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return -y, x
    elif zone == 7:
        return x, -y

def fromZone0(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return -y, x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return y, -x
    elif zone == 7:
        return x, -y


def lineZone0(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    d = 2*dy - dx
    incE = 2*dy
    incNE = 2*(dy - dx)
    x = x1
    y = y1
    points = []
    while x <= x2:
        points.append((x, y))
        if d > 0:
            y += 1
            d += incNE
        else:
            d += incE
        x += 1
    return points


def midpoint8way(x1, y1, x2, y2, color=(1,1,1)):
    zone = findZone(x1, y1, x2, y2)
    x1z, y1z = toZone0(x1, y1, zone)
    x2z, y2z = toZone0(x2, y2, zone)

    if x1z > x2z:
        x1z, x2z = x2z, x1z
        y1z, y2z = y2z, y1z

    pointsZone0 = lineZone0(x1z, y1z, x2z, y2z)

    glColor3f(*color)
    glBegin(GL_POINTS)
    for px, py in pointsZone0:
        xOrig, yOrig = fromZone0(px, py, zone)
        glVertex2i(int(xOrig), int(yOrig))
    glEnd()


def drawPixel(x, y, color=(1,1,1)):
    glColor3f(*color)
    glBegin(GL_POINTS)
    glVertex2i(int(x), int(y))
    glEnd()


def pixelCatcher(x):
    global gameOver
    if not gameOver:
        color = (1, 1, 1)  #WHITE   
    else:
       color = (1, 0, 0)  #red 

    catcherTopWidth = 100
    catcherBottomWidth = 80
    catcherHeight = 20

    centerY = 50
    topY = centerY + catcherHeight // 2
    bottomY = centerY - catcherHeight // 2

    topLeft = x - catcherTopWidth // 2
    topRight = x + catcherTopWidth // 2
    bottomLeft = x - catcherBottomWidth // 2
    bottomRight = x + catcherBottomWidth // 2

    midpoint8way(topLeft, topY, topRight, topY, color)
    midpoint8way(bottomLeft, bottomY, bottomRight, bottomY, color)
    midpoint8way(topLeft, topY, bottomLeft, bottomY, color)
    midpoint8way(topRight, topY, bottomRight, bottomY, color)


def draw_diamond(x, y):
    global diamondColor
    vSize = 15
    hSize = 8
    midpoint8way(x, y + vSize, x + hSize, y, diamondColor)
    midpoint8way(x + hSize, y, x, y - vSize, diamondColor)
    midpoint8way(x, y - vSize, x - hSize, y, diamondColor)
    midpoint8way(x - hSize, y, x, y + vSize, diamondColor)

# Reset 

def reset_diamond():
    global diamondX, diamondY, diamondColor
    diamondX = random.randint(50, windowWidth - 50)
    diamondY = windowHeight - 10
    diamondColor = (random.random(), random.random(), random.random())

def draw_ui():
    # Reset button
    blue = (0, 1, 1)
    midpoint8way(20, windowHeight - 30, 40, windowHeight - 30, blue)
    midpoint8way(20, windowHeight - 30, 30, windowHeight - 40, blue)
    midpoint8way(20, windowHeight - 30, 30, windowHeight - 20, blue)

    # Pause button
    yellow = (1, 1, 0)
    if not paused:
        # Pause 
        midpoint8way(windowWidth//2 - 10, windowHeight - 40, windowWidth//2 - 10, windowHeight - 20, yellow)
        midpoint8way(windowWidth//2 + 10, windowHeight - 40, windowWidth//2 + 10, windowHeight - 20, yellow)
    else:
        px = windowWidth // 2 - 10
        py = windowHeight - 40
        midpoint8way(px, py, px, py + 20, yellow)
        midpoint8way(px, py, px + 20, py + 10, yellow)
        midpoint8way(px, py + 20, px + 20, py + 10, yellow)

    # Exit button
    red = (1, 0, 0)
    midpoint8way(windowWidth - 40, windowHeight - 40, windowWidth - 20, windowHeight - 20, red)
    midpoint8way(windowWidth - 40, windowHeight - 20, windowWidth - 20, windowHeight - 40, red)

# Display 

def draw():
    glClear(GL_COLOR_BUFFER_BIT)
    pixelCatcher(catcherX)
    if not gameOver:
        draw_diamond(diamondX, diamondY)
    draw_ui()
    glutSwapBuffers()

# Movement and game logic

lastTime = 0

def idle():
    global diamondY, diamondX, catcherX, score, lastTime, diamondSpeed, gameOver, catcherVelocity

    if paused or gameOver:
        pass
    else:
        catcherX = catcherX + catcherVelocity
        if catcherX < 50:
            catcherX = 50
        if catcherX > windowWidth - 50:
            catcherX = windowWidth - 50

        currentTime = glutGet(GLUT_ELAPSED_TIME)

        if currentTime - lastTime > 50:
            diamondY = diamondY - diamondSpeed
            lastTime = currentTime

            if diamondY <= 55:
                if diamondX >= catcherX - 50 and diamondX <= catcherX + 50:
                    score = score + 1
                    if diamondSpeed < 25:
                        diamondSpeed = diamondSpeed + 1
                    print("Score:", score)
                    reset_diamond()
                else:
                    gameOver = True
                    print("Game Over! Final Score:", score)

    glutPostRedisplay()


# Input 

def special_keys(key, x, y):
    global catcherVelocity
    if not gameOver:
        if key == GLUT_KEY_LEFT:
            catcherVelocity = -catcherSpeed
        elif key == GLUT_KEY_RIGHT:
            catcherVelocity = catcherSpeed
    glutPostRedisplay()

def special_keys_up(key, x, y):
    global catcherVelocity
    if key == GLUT_KEY_LEFT or key == GLUT_KEY_RIGHT:
        catcherVelocity = 0
    glutPostRedisplay()

def mouse(button, state, x, y):
    global paused, score, diamondSpeed, gameOver

    if state == GLUT_DOWN:  #button pressed
        y = windowHeight - y  
        # Reset
        if x >= 10 and x <= 50 and y >= windowHeight - 50 and y <= windowHeight - 10:
          if not paused: #can be reset only if game is not paused
            reset_diamond()
            score = 0
            diamondSpeed = 5
            gameOver = False
            print("Game Reset")

        #pasued
        elif x >= (windowWidth // 2 - 20) and x <= (windowWidth // 2 + 20) and y >= windowHeight - 50 and y <= windowHeight - 10:
            if not gameOver: #can be reset only if game is not over
                paused = not paused
                if paused:
                    print("Paused")
                else:
                    print("Resumed")

        # exit
        elif x >= windowWidth - 50 and x <= windowWidth - 10 and y >= windowHeight - 50 and y <= windowHeight - 10:
            print("Game Ended")
            glutLeaveMainLoop()

# OpenGL 

def init():
    glClearColor(0, 0, 0, 1)
    glMatrixMode(GL_PROJECTION)
    gluOrtho2D(0, windowWidth, 0, windowHeight)
    glPointSize(2)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(windowWidth, windowHeight)
    glutCreateWindow(b"Catch the Diamonds - Midpoint Line 8-Way Zones")
    glutDisplayFunc(draw)
    glutSpecialFunc(special_keys)
    glutSpecialUpFunc(special_keys_up)
    glutMouseFunc(mouse)
    glutIdleFunc(idle)
    init()
    glutMainLoop()

if __name__ == "__main__":
    main()
