from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random
import os

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            return int(open(HIGHSCORE_FILE).read())
        except:
            return 0
    return 0

def save_highscore(score):
    open(HIGHSCORE_FILE, "w").write(str(score))


dino_y = 0
vy = 0
gravity = 0.28
jump_power = 4.5

obs_x = 120
obs_type = 0

score = 0
high_score = load_highscore()
game_over = False


def init():
    glClearColor(0.5, 0.8, 1.0, 1)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    glLightfv(GL_LIGHT0, GL_POSITION, [50, 100, 50, 1])
    glEnable(GL_COLOR_MATERIAL)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, 800/400, 1, 300)
    glMatrixMode(GL_MODELVIEW)


def box(x, y, z, w, h, d, r, g, b):
    glColor3f(r, g, b)
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(w, h, d)
    glutSolidCube(1)
    glPopMatrix()


def draw_text(x, y, text):
    glDisable(GL_LIGHTING)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 800, 0, 400)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glColor3f(0, 0, 0)
    glRasterPos2f(x, y)

    for c in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_LIGHTING)


def reset_game():
    global dino_y, vy, obs_x, score, game_over, obs_type
    dino_y = vy = score = 0
    obs_x = 120
    game_over = False
    obs_type = random.randint(0, 2)


def draw_dino():
    x = -10
    y = 5 + dino_y

    box(x, y+2.2, 0, 2.0, 1.8, 1.6, 0.4, 0.8, 0.2)
    box(x+1.2, y+3.5, 0, 1.2, 1.5, 1.2, 0.5, 0.9, 0.3)
    box(x+2.0, y+4.5, 0, 2.5, 2.0, 2.0, 0.5, 0.9, 0.3)

    box(x+0.3, y+0.8, 0.6, 0.8, 1.2, 0.8, 0.2, 0.6, 0.1)
    box(x+0.3, y+0.8, -0.6, 0.8, 1.2, 0.8, 0.2, 0.6, 0.1)

    box(x-1.6, y+2.2, 0, 1.5, 0.8, 1.0, 0.4, 0.8, 0.2)


def draw_cactus(x, t):
    if t == 0:
        box(x, 5, 0, 2, 8, 2, 0.1, 0.5, 0.1)
    elif t == 1:
        box(x, 7, 0, 2.5, 12, 2.5, 0.1, 0.4, 0.1)
    else:
        box(x, 6, 0, 2, 10, 2, 0.1, 0.5, 0.1)
        box(x+2, 8, 0, 2, 5, 1.5, 0.1, 0.5, 0.1)
        box(x-2, 7, 0, 2, 4, 1.5, 0.1, 0.5, 0.1)


def display():
    global obs_x, obs_type, score, high_score, game_over

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(-25, 15, 40, 15, 10, 0, 0, 1, 0)

    box(80, 0, 0, 350, 2, 30, 0.4, 0.3, 0.2)
    box(80, 1, 0, 350, 0.5, 30, 0.2, 0.8, 0.2)

    draw_dino()
    draw_cactus(obs_x, obs_type)

    if not game_over:
        obs_x -= 1.0

        if obs_x < -40:
            obs_x = random.randint(120, 170)
            obs_type = random.randint(0, 2)
            score += 1

        if -15 < obs_x < -5 and dino_y < 6:
            game_over = True
            if score > high_score:
                high_score = score
                save_highscore(high_score)

    draw_text(10, 370, f"Score: {score}")
    draw_text(10, 340, f"High Score: {high_score}")

    if game_over:
        draw_text(350, 220, "GAME OVER")
        draw_text(325, 190, "Press 'R' to Restart")

    glutSwapBuffers()



def update(v):
    global dino_y, vy

    if not game_over:
        vy -= gravity
        dino_y += vy

        if dino_y < 0:
            dino_y = 0
            vy = 0

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)


def keyboard(key, x, y):
    global vy

    if key == b' ' and dino_y == 0 and not game_over:
        vy = jump_power

    if key in [b'r', b'R']:
        reset_game()


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800, 400)
glutCreateWindow(b"3D Dino Run")

init()
glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutTimerFunc(16, update, 0)

glutMainLoop()