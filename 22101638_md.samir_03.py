from math import cos, sin, atan2, sqrt, pi
import random
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math


losAngleDeg = 3.0
gunRange = 800.0

gunBaseX = 40.0
gunBarrelLength = 80.0

cheatStaticEye = None
cheatStaticAngle = 0.0

missedLimit = 10

pulseSpeed = 5.0
pulseAmpl = 0.35

winW, winH = 1000, 800
aspect = winW / winH

gridLength = 600
tile = 60
fovYDefault = 120
fovYCheatFpv = 95
bulletSpeed = 50.0
enemySpeed = 0.5
playerStep = 12.0
playerTurn = 4.0
enemyCount = 5
bulletSize = 24
playerRadius = 35
enemyRadiusBase = 40

randVar = 423

cameraPos = (0, 500, 500)
camRadius = 950.0
camAngle = 0.0
camHeight = 420.0
firstPerson = False

fovY = 120
playerX, playerY = 0.0, 0.0
playerAngleDeg = 0.0
playerAlive = True

lives = 5
score = 0
missed = 0
gameOver = False
cheatMode = False        
cheatFollow = False      
bullets = []
enemies = []
keysDown = set()
specialDown = set()

quad = None

def drawText(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))

def beginHud():
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

def endHud():
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def drawCheckerGrid():
    tilesPerSide = int((gridLength * 2) // tile)
    start = -gridLength
    glBegin(GL_QUADS)
    for i in range(tilesPerSide):
        for j in range(tilesPerSide):
            x0 = start + i * tile
            y0 = start + j * tile
            x1 = x0 + tile
            y1 = y0 + tile
            if (i + j) % 2 == 0:
                glColor3f(1.0, 1.0, 1.0)
            else:
                glColor3f(0.75, 0.60, 0.95)
            glVertex3f(x0, y1, 0)
            glVertex3f(x1, y1, 0)
            glVertex3f(x1, y0, 0)
            glVertex3f(x0, y0, 0)
    glEnd()

def drawWalls():
    wallH = 140

    def wallStrip(x0, y0, x1, y1, r, g, b):
        glColor3f(r, g, b)
        glBegin(GL_QUADS)
        glVertex3f(x0, y0, 0); glVertex3f(x1, y1, 0)
        glVertex3f(x1, y1, wallH); glVertex3f(x0, y0, wallH)
        glEnd()

    wallStrip(-gridLength,  gridLength,  gridLength,  gridLength, 0.0, 0.2, 1.0)
    wallStrip( gridLength, -gridLength,  gridLength,  gridLength, 0.0, 1.0, 1.0)
    wallStrip(-gridLength, -gridLength,  gridLength, -gridLength, 1.0, 1.0, 1.0)
    wallStrip(-gridLength, -gridLength, -gridLength,  gridLength, 0.1, 1.0, 0.1)

def drawPlayer():
    glPushMatrix()
    glTranslatef(playerX, playerY, 0)
    if gameOver:
        glRotatef(90, 0, 1, 0)
    glRotatef(playerAngleDeg, 0, 0, 1)
    # Gun body
    glPushMatrix()
    glColor3f(0.15, 0.15, 0.15)
    glTranslatef(40, 0, 65)
    glRotatef(90, 0, 1, 0)
    gluCylinder(gluNewQuadric(), 14, 7, 80, 18, 1)
    glPopMatrix()

    # Head
    glPushMatrix()
    glColor3f(0.00, 0.00, 0.00)
    glTranslatef(0, 0, 135)
    gluSphere(quad, 26, 16, 16)
    glPopMatrix()
     # Torso
    glPushMatrix()
    glColor3f(0.35, 0.6, 0.45)
    glScalef(0.9, 0.5, 1.0)
    glTranslatef(0, 0, 70)
    glutSolidCube(90)
    glPopMatrix()
    # Arms
    def arm(side):
        glPushMatrix()
        glColor3f(0.95, 0.85, 0.70)
        glTranslatef(8, side * 58, 92)
        glRotatef(90, 0, 1, 0)
        gluCylinder(quad, 8, 8, 55, 12, 2)
        glTranslatef(0, 0, 55)
        gluCylinder(gluNewQuadric(), 14, 7, 20, 18, 1)
        glPopMatrix()
    arm(+0.5); arm(-0.5)

    # Legs
    def leg(side):
        glPushMatrix()
        glTranslatef(0, side * 18, 5)
        glColor3f(0.1, 0.25, 0.9)
        glScalef(0.35, 0.35, 1.4)
        glutSolidCube(60)
        glPopMatrix()
    leg(+1); leg(-1)



    # Muzzle cap
    glPushMatrix()
    glColor3f(0.05, 0.05, 0.05)
    glTranslatef(40 + 30, 0, 65)
    gluSphere(quad, 4, 10, 10)
    glPopMatrix()

    glPopMatrix()

def playerMuzzleWorld():
    ang = pi * playerAngleDeg / 180.0
    tip = gunBaseX + gunBarrelLength
    mx = playerX + cos(ang) * tip
    my = playerY + sin(ang) * tip
    mz = 65.0
    return mx, my, mz

def canHitEnemy(e):
    mx, my, mz = playerMuzzleWorld()
    angleRad = pi * playerAngleDeg / 180.0
    dx = cos(angleRad)
    dy = sin(angleRad)
    vx = e["x"] - mx
    vy = e["y"] - my
    t = (vx * dx) + (vy * dy)

    if t <= 0:
        return False
    if t > gunRange:
        return False

    px = vx - (t * dx)
    py = vy - (t * dy)
    perpDistSquared = (px * px) + (py * py)
    scale = 1.0 + (pulseAmpl * sin(e["pulseT"]))
    hitRadius = enemyRadiusBase * scale * 0.9

    if perpDistSquared > (hitRadius * hitRadius):
        return False

    ix = mx + (dx * t)
    iy = my + (dy * t)
    if not worldInsideBounds(ix, iy, pad=10):
        return False

    return True


def drawBullets():
    for b in bullets:
        glPushMatrix()
        glTranslatef(b["x"], b["y"], 40)
        glColor3f(1.0, 0.3, 0.2)
        glScalef(0.35, 0.35, 0.35)
        glutSolidCube(bulletSize * 2)
        glPopMatrix()

def drawEnemy(e):
    s = 1.0 + pulseAmpl * sin(e["pulseT"])
    rMain = enemyRadiusBase * s
    rCap = rMain * 0.55

    glPushMatrix()
    glTranslatef(e["x"], e["y"], rMain * 0.5)
    breath = 0.5 + 0.5 * sin(e["pulseT"])
    glColor3f(0.75 + 0.10 * breath, 0.05, 0.05)
    gluSphere(quad, rMain, 18, 18)

    glPushMatrix()
    glTranslatef(0, 0, rMain * 0.8)
    glColor3f(0.05, 0.05, 0.05)
    gluSphere(quad, rCap, 14, 14)
    glPopMatrix()

    glPopMatrix()

def drawEnemies():
    for e in enemies:
        drawEnemy(e)


def spawnEnemy():
    while True:
        ex = random.uniform(-gridLength * 0.85, gridLength * 0.85)
        ey = random.uniform(-gridLength * 0.85, gridLength * 0.85)
        if sqrt((ex - playerX) ** 2 + (ey - playerY) ** 2) > 200:
            return {"x": ex, "y": ey, "pulseT": random.uniform(0, 6.28)}

def resetGame():
    global playerX, playerY, playerAngleDeg, playerAlive
    global lives, score, missed, gameOver, bullets, enemies
    playerX = 0.0; playerY = 0.0
    playerAngleDeg = 0.0
    playerAlive = True
    lives = 5; score = 0; missed = 0
    bullets.clear()
    enemies[:] = [spawnEnemy() for _ in range(enemyCount)]
    gameOver = False

def worldInsideBounds(x, y, pad=0):
    return (-gridLength + pad <= x <= gridLength - pad
            and -gridLength + pad <= y <= gridLength - pad)

def fireBullet():
    if gameOver or len(bullets) > 0:
        return
    mx, my, _ = playerMuzzleWorld()
    bullets.append({"x": mx, "y": my, "ang": playerAngleDeg})

def updatePlayer(dt):
    global playerX, playerY, playerAngleDeg
    if gameOver:
        return
    if b'a' in keysDown:
        playerAngleDeg = playerAngleDeg + playerTurn
    if b'd' in keysDown:
        playerAngleDeg = playerAngleDeg - playerTurn
    forward = 0.0
    if b'w' in keysDown:
        forward = forward + 1.0
    if b's' in keysDown:
        forward = forward - 1.0
    if forward != 0.0:
        angleRad = (pi * playerAngleDeg) / 180.0
        dirX = cos(angleRad)
        dirY = sin(angleRad)
        moveX = dirX * playerStep * forward
        moveY = dirY * playerStep * forward
        nextX = playerX + moveX
        nextY = playerY + moveY
        if worldInsideBounds(nextX, nextY, pad=30):
            playerX = nextX
            playerY = nextY


def updateCameraFromSpecial():
    global camHeight, camAngle, cameraPos, fovY
    if GLUT_KEY_UP in specialDown:
        camHeight = camHeight + 10
    if GLUT_KEY_DOWN in specialDown:
        camHeight = camHeight - 10
        if camHeight < 60:
            camHeight = 60
    if GLUT_KEY_LEFT in specialDown:
        camAngle = camAngle + 0.03
    if GLUT_KEY_RIGHT in specialDown:
        camAngle = camAngle - 0.03
    if not firstPerson:
        cx = camRadius * cos(camAngle)
        cy = camRadius * sin(camAngle)
        cz = camHeight
        cameraPos = (cx, cy, cz)
    if firstPerson and cheatMode and cheatFollow:
        fovY = fovYCheatFpv
    else:
        fovY = fovYDefault


def updateBullets(dt):
    global missed, bullets, gameOver
    if gameOver:
        return
    alive = []
    for b in bullets:
        ang = pi * b["ang"] / 180.0
        b["x"] += cos(ang) * bulletSpeed
        b["y"] += sin(ang) * bulletSpeed
        if worldInsideBounds(b["x"], b["y"], pad=10):
            alive.append(b)
        else:
            if missed < missedLimit:
                missed =missed +1
            if missed >= missedLimit:
                endGame()
                break
    bullets = alive

def updateEnemies(dt):
    global lives, gameOver,enemies

    i = 0
    while i < len(enemies):
        e = enemies[i]
        e["pulseT"] = e["pulseT"] + (dt * pulseSpeed)
        dx = playerX - e["x"]
        dy = playerY - e["y"]
        d = sqrt(dx * dx + dy * dy)
        if d < 0.000001:
            d = 0.000001
        ux = dx / d
        uy = dy / d
        e["x"] = e["x"] + (enemySpeed * ux)
        e["y"] = e["y"] + (enemySpeed * uy)
        left = -gridLength + 20
        right = gridLength - 20
        bottom = -gridLength + 20
        top = gridLength - 20
        if e["x"] < left:
            e["x"] = left
        if e["x"] > right:
            e["x"] = right
        if e["y"] < bottom:
            e["y"] = bottom
        if e["y"] > top:
            e["y"] = top
        hitDist = playerRadius + (enemyRadiusBase * 0.8)
        dx2 = playerX - e["x"]
        dy2 = playerY - e["y"]
        d2 = sqrt(dx2 * dx2 + dy2 * dy2)
        if (not gameOver) and (d2 < hitDist):
            lives = lives - 1
            enemies[i] = spawnEnemy() 
            if lives <= 0:
                endGame()
        i = i + 1         

def endGame():
    global gameOver, playerAlive
    playerAlive = False
    gameOver = True

def lineOfSightToEnemy(e):
    dx = e["x"] - playerX
    dy = e["y"] - playerY
    angTo = atan2(dy, dx) * (180.0 / pi)
    delta = angTo - playerAngleDeg
    while delta > 180:
        delta = delta - 360
    while delta < -180:
        delta = delta + 360
    if abs(delta) > losAngleDeg:
        return False
    d = sqrt((e["x"] - playerX) ** 2 + (e["y"] - playerY) ** 2)
    return d <= gunRange

def updateCollisionsAndScore():
    global score, enemies, bullets

    hitIndices = [] 
    for i in range(len(enemies)):
        e = enemies[i]
        enemyHit = False

        for j in range(len(bullets)):
            b = bullets[j]
            dx = e["x"] - b["x"]
            dy = e["y"] - b["y"]
            d = sqrt(dx * dx + dy * dy)
            if d < (enemyRadiusBase * 0.9):
                score = score + 1
                enemyHit = True
                break 
        if enemyHit:
            if i not in hitIndices:
                hitIndices.append(i)
    idx = len(hitIndices) - 1
    while idx >= 0:
        enemyIndex = hitIndices[idx]
        enemies[enemyIndex] = spawnEnemy()
        idx = idx-1


def cheatStep(dt):
    if not cheatMode or gameOver:
        return
    global playerAngleDeg
    playerAngleDeg += 1.6
    if len(bullets) > 0:
        return
    mx, my, _ = playerMuzzleWorld()
    ang = pi * playerAngleDeg / 180.0
    dx, dy = cos(ang), sin(ang)

    bestT = 1e9
    targetFound = False
    for e in enemies:
        vx = e["x"] - mx
        vy = e["y"] - my
        t = vx * dx + vy * dy
        if t <= 0 or t > gunRange:
            continue
        if canHitEnemy(e):
            if t < bestT:
                bestT = t
                targetFound = True

    if targetFound:
        fireBullet()


def keyboardListener(key, x, y):
    global cheatMode, cheatFollow, firstPerson, gameOver
    keysDown.add(key)
    if key == b' ' and not gameOver:
        fireBullet()
    if key == b'c':
        cheatMode = not cheatMode
        if cheatMode and firstPerson and not cheatFollow:
            captureCheatStaticEye()
        if not cheatMode:
            cheatFollow = False
    if key == b'v':
        if firstPerson and cheatMode:
            cheatFollow = not cheatFollow
            if not cheatFollow:
                captureCheatStaticEye()
    if key == b'r':
        resetGame()

def keyboardUpListener(key, x, y):
    if key in keysDown:
        keysDown.remove(key)

def specialKeyListener(key, x, y):
    specialDown.add(key)

def specialUpListener(key, x, y):
    if key in specialDown:
        specialDown.remove(key)

def mouseListener(button, state, x, y):
    global firstPerson
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN and not gameOver:
        fireBullet()
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        firstPerson = not firstPerson
        if firstPerson and cheatMode and not cheatFollow:
            captureCheatStaticEye()

def captureCheatStaticEye():
    global cheatStaticEye,cheatStaticAngle
    rad = math.radians(playerAngleDeg + 90)
    gunZ = 70
    camOffset = 120
    eyeX = playerX - math.cos(rad) * 20
    eyeY = playerY - math.sin(rad) * 20
    eyeZ = gunZ + camOffset
    cheatStaticEye = (eyeX, eyeY, eyeZ)
    cheatStaticAngle = playerAngleDeg

def setupCamera():
    global cameraPos
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, aspect, 0.1, 3000.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    if firstPerson:
        if cheatMode:
            if cheatFollow:
                rad = math.radians(playerAngleDeg + 0)
                gunZ = 70
                camOffset = 120
                eyeX = playerX - math.cos(rad) * 25
                eyeY = playerY - math.sin(rad) * 25
                eyeZ = gunZ + camOffset
                centerX = eyeX + math.cos(rad) * 200
                centerY = eyeY + math.sin(rad) * 200
                centerZ = eyeZ
                gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, 0, 0, 1)
            else:
                if cheatStaticEye is None:
                    captureCheatStaticEye()
                rad = math.radians(cheatStaticAngle + 0)
                eyeX, eyeY, eyeZ = cheatStaticEye
                centerX = eyeX + math.cos(rad) * 200
                centerY = eyeY + math.sin(rad) * 200
                centerZ = eyeZ
                gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, 0, 0, 1)
        else:
            rad = math.radians(playerAngleDeg + 0)
            gunZ = 70
            camOffset = 120
            eyeX = playerX - math.cos(rad) * 20
            eyeY = playerY - math.sin(rad) * 20
            eyeZ = gunZ + camOffset
            centerX = eyeX + math.cos(rad) * 200
            centerY = eyeY + math.sin(rad) * 200
            centerZ = eyeZ
            gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, 0, 0, 1)
    else:
        x, y, z = cameraPos
        gluLookAt(x, y, z, 0, 0, 0, 0, 0, 1)

_prevTime = None
def idle():
    global _prevTime
    tMs = glutGet(GLUT_ELAPSED_TIME)
    if _prevTime is None:
        _prevTime = tMs
    dt = (tMs - _prevTime) / 1000.0
    _prevTime = tMs

    if not gameOver:
        updatePlayer(dt)
        cheatStep(dt)
        updateBullets(dt)
        updateEnemies(dt)
        updateCollisionsAndScore()
    updateCameraFromSpecial()
    glutPostRedisplay()

def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, winW, winH)

    setupCamera()

    drawCheckerGrid()
    drawWalls()
    drawBullets()
    drawEnemies()
    drawPlayer()

    beginHud()
    glColor3f(1, 1, 1)
    drawText(10, 770, f"Player Life Remaining: {lives}")
    drawText(10, 744, f"Game Score: {score}")
    drawText(10, 718, f"Player Bullets Missed: {missed}/{missedLimit}")
    if cheatMode:
        drawText(10, 690, "CHEAT MODE: ON (C to toggle)")
    if gameOver:
        drawText(360, 400, "GAME OVER — Press R to Restart")
    endHud()

    glutSwapBuffers()

def main():
    global quad
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(winW, winH)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"3D OpenGL Intro")

    glEnable(GL_DEPTH_TEST)
    glClearColor(0.0, 0.0, 0.0, 1.0)

    quad = gluNewQuadric()

    glutDisplayFunc(showScreen)
    glutKeyboardFunc(keyboardListener)
    glutKeyboardUpFunc(keyboardUpListener)
    glutSpecialFunc(specialKeyListener)
    glutSpecialUpFunc(specialUpListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)

    glutMainLoop()

if __name__ == "__main__":
    resetGame()
    main()
