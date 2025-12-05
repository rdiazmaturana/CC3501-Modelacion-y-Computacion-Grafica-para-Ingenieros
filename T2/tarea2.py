import pyglet
from OpenGL.GL import *
import numpy as np
from objetos.Aros import Aros
from objetos.Misiles import Misiles
from objetos.Muro import Muro
from objetos.Nave import Nave
from objetos.Señal import Señal
from objetos.SombraNave import SombraNave
from objetos.Tanque import Tanque
from objetos.TorreElectrica import TorreElectrica


window = pyglet.window.Window(width=800, height=600, resizable=True)

# inicialización cámara en perspectiva ortográfica isométrica
glClearColor(0.0, 0.0, 1.0, 0.0)
glEnable(GL_DEPTH_TEST)
glMatrixMode(GL_PROJECTION)
glLoadIdentity()
glOrtho(-600, 600, -500, 500, -600, 600)
glMatrixMode(GL_MODELVIEW)


# traslación de la cámara para que las naves siempre sean visibles
camera_pos = np.array([0, 0, 0], dtype=np.float32)
camera_rot = np.array([0, 0, 0], dtype=np.float32)
camera_advance = 0
camera_rotate_y = 0

def update(dt):
    global camera_rotate_y, camera_advance, camera_pos, camera_rot
    camera_rot[1] += np.pi * camera_rotate_y
    camera_pos[0] += camera_advance * np.cos(np.radians(camera_rot[1])) * np.cos(np.radians(camera_rot[2]))
    camera_pos[1] += camera_advance * np.sin(np.radians(camera_rot[2]))
    camera_pos[2] += camera_advance * -np.sin(np.radians(camera_rot[1])) * np.cos(np.radians(camera_rot[2]))
    glLoadIdentity()
    glRotatef(30, 1, 0, 0)
    glRotatef(45, 0, 1, 0)
    glTranslatef(*camera_pos)


# creación de las naves y los objetos 
# naves
colorNavesPrincipales = np.array([
                                # color alas de la nave
                                (1, 0, 0), (1, 0, 0), (1, 1, 1), (1, 1, 1),

                                # color cuerpo de la nave
                                (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1),
                                (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1),
                                (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1),

                                # color ventanas
                                (0.2, 0.8, 1.0), (0.2, 0.8, 1.0)

                                ], dtype=np.float32)

naveLider = Nave((0, 0, 0), 1/3, 0, 0)
sombraLider = SombraNave((0, 0, 0), 1/3, 0)

nave2 = Nave((-150/3, 0, 160/3), 1/3, 0, 0)
sombra2 = SombraNave((-150/3, 0, 160/3), 1/3, 0)

nave3 = Nave((-150/3, 0, -160/3), 1/3, 0, 0)
sombra3 = SombraNave((-150/3, 0, -160/3), 1/3, 0)

# objetos
muro1 = Muro((0, 200/3, -400), 1/3, -np.pi/2)
muro2 = Muro((-333, 200/3, -400), 1/3, -np.pi/2)
torre = TorreElectrica((500, 0, -200), 1, 0)
tanque1 = Tanque((400, 41.7, -400), 1, -np.pi/4)
tanque2 = Tanque((400, 41.7, 0), 1, 0)
misil1 = Misiles((600,0, 200), 1/2)
misil2 = Misiles((600, 0, -200), 1/2)
misil3 = Misiles((700, 0, 200), 1/2)
misil4 = Misiles((700, 0, -200), 1/2)
aro1 = Aros((500,500,0), 1/5,0,0)
aro2 = Aros((600,500,0), 1/5,0,0)
aro3 = Aros((700,500,0), 1/5,0,0)
señal = Señal((0,0,0), 1, 0)


# Dibujo de las naves
@window.event
def on_draw():
    window.clear()
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    #inicializar movimiento de las naves y sombras
    nave2.updateVuelo()
    sombra2.updateMoveSombra()

    naveLider.updateVuelo()
    sombraLider.updateMoveSombra()

    nave3.updateVuelo()
    sombra3.updateMoveSombra()

    #objetos
    tanque1.disparo_tanque()
    tanque1.draw_tanque()
    tanque2.disparo_tanque()
    tanque2.draw_tanque()
    torre.draw_rayo()
    torre.draw_torre()
    muro1.draw_muro_faces()
    muro1.draw_muro_edges()
    muro2.draw_muro_faces()
    muro2.draw_muro_edges()
    misil1.draw_misil()
    misil1.draw_señal()
    misil2.draw_misil()
    misil2.draw_señal()
    misil3.draw_misil()
    misil3.draw_señal()
    misil4.draw_misil()
    misil4.draw_señal()
    aro1.draw_Aros()
    aro1.draw_Aros_Sombra()
    aro2.draw_Aros()
    aro2.draw_Aros_Sombra()
    aro3.draw_Aros()
    aro3.draw_Aros_Sombra()
    señal.draw_señal()

    #naves y sombras
    nave2.draw_nave_faces(colorNavesPrincipales)
    sombra2.draw_sombra()

    naveLider.draw_nave_faces(colorNavesPrincipales)
    sombraLider.draw_sombra()

    nave3.draw_nave_faces(colorNavesPrincipales)
    sombra3.draw_sombra()

# Movimiento de la cámara y de las naves
@window.event
def on_key_press(symbol, modifiers):
    global camera_advance, camera_rotate_y
    if symbol == pyglet.window.key.W:
        camera_advance = -10
        
        naveLider.advance = 10
        sombraLider.sombraAdvance = 10

        nave2.advance = 10
        sombra2.sombraAdvance = 10

        nave3.advance = 10
        sombra3.sombraAdvance = 10
    elif symbol == pyglet.window.key.S:
        camera_advance = 10
        
        naveLider.advance = -10
        sombraLider.sombraAdvance = -10

        nave2.advance = -10
        sombra2.sombraAdvance = -10

        nave3.advance = -10
        sombra3.sombraAdvance = -10

    elif symbol == pyglet.window.key.D:
        camera_rotate_y = -3

        naveLider.rotate_y = -3
        sombraLider.sombraRotate_y = -3

        nave2.rotate_y = -3
        sombra2.sombraRotate_y = -3

        nave3.rotate_y = -3
        sombra3.sombraRotate_y = -3
    elif symbol == pyglet.window.key.A:
        camera_rotate_y = 3

        naveLider.rotate_y = 3
        sombraLider.sombraRotate_y = 3

        nave2.rotate_y = 3
        sombra2.sombraRotate_y = 3

        nave3.rotate_y = 3
        sombra3.sombraRotate_y = 3

@window.event
def on_key_release(symbol, modifiers):
    global camera_advance, camera_rotate_y
    if symbol == pyglet.window.key.W:
        camera_advance = 0
        
        naveLider.advance = 0
        sombraLider.sombraAdvance = 0

        nave2.advance = 0
        sombra2.sombraAdvance = 0

        nave3.advance = 0
        sombra3.sombraAdvance = 0
    elif symbol == pyglet.window.key.S:
        camera_advance = 0
        
        naveLider.advance = 0
        sombraLider.sombraAdvance = 0

        nave2.advance = 0
        sombra2.sombraAdvance = 0

        nave3.advance = 0
        sombra3.sombraAdvance = 0

    elif symbol == pyglet.window.key.D:
        camera_rotate_y = 0

        naveLider.rotate_y = 0
        sombraLider.sombraRotate_y = 0

        nave2.rotate_y = 0
        sombra2.sombraRotate_y = 0

        nave3.rotate_y = 0
        sombra3.sombraRotate_y = 0
    elif symbol == pyglet.window.key.A:
        camera_rotate_y = 0

        naveLider.rotate_y = 0
        sombraLider.sombraRotate_y = 0

        nave2.rotate_y = 0
        sombra2.sombraRotate_y = 0

        nave3.rotate_y = 0
        sombra3.sombraRotate_y = 0

@window.event
def on_mouse_drag(x, y, dx, dy, buttons, modifiers):
    global camera_rot
    camera_rot[2] += dy

    naveLider.rotation[2] += dy
    sombraLider.sombraRotation[2] += dy

    nave2.rotation[2] += dy
    sombra2.sombraRotation[2] += dy

    nave3.rotation[2] += dy
    sombra3.sombraRotation[2] += dy

def updateBala(dt, tanque):
    if tanque.balaPosition > -2000: 
        tanque.balaPosition -= 200*dt
    elif tanque.balaPosition <= -2000:
        tanque.balaPosition = 0

def updateMisil(dt, misil):
    if misil.misilPosition >= 0 and misil.misilPosition < 1000: 
        misil.misilPosition += 200*dt
    else:
        misil.misilPosition = 0


if __name__ == '__main__':
    pyglet.clock.schedule_interval(updateBala, 1/60, tanque1)
    pyglet.clock.schedule_interval(updateBala, 1/60, tanque2)
    pyglet.clock.schedule_interval(updateMisil, 1/60, misil1)
    pyglet.clock.schedule_interval(updateMisil, 1/60, misil2)
    pyglet.clock.schedule_interval(updateMisil, 1/60, misil3)
    pyglet.clock.schedule_interval(updateMisil, 1/60, misil4)
    pyglet.clock.schedule_interval(update, 1 / 60)
    pyglet.app.run()