import pyglet
from OpenGL.GL import *
import numpy as np
import random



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


# transformaciones necesarias para inicializar los objetos
def traslacion(vectorDesplazamiento, Vertices):
    for vertice in Vertices:
        vertice[0] += vectorDesplazamiento[0]
        vertice[1] += vectorDesplazamiento[1]
        vertice[2] += vectorDesplazamiento[2]
    return Vertices

def escalamiento(a, Vertices):
    arregloEscalamiento = np.array([
                                    (a, 0, 0),
                                    (0, a, 0),
                                    (0, 0, a)
                                    ], dtype=np.float32)
    
    return np.dot(Vertices, arregloEscalamiento)

def rotacion_y(angulo, Vertices):
    cos_theta = np.cos(angulo)
    sin_theta = np.sin(angulo)
    matrizRotacion_y = np.array([
                                (cos_theta,0,sin_theta),
                                (0,1,0),
                                (-sin_theta,0,cos_theta)
                                ], dtype = np.float32)
    return np.dot(Vertices, matrizRotacion_y)

def rotacion_z(angulo, Vertices):
    cos_theta = np.cos(angulo)
    sin_theta = np.sin(angulo)
    matrizRotacion_z = np.array([
                                (cos_theta,-sin_theta,0),
                                (sin_theta,cos_theta,0),
                                (0,0,1)
                                ], dtype = np.float32)
    return np.dot(Vertices, matrizRotacion_z)


# clases para la creación de las naves
class Nave():
    def __init__(self, vTraslacion, escala, angulo_y, angulo_z):
        # características para formar la figura de la nave
        self.verticesOriginales = np.array([
                                # cuerpo de la nave
                                (150,200,0), (0,230,0), (0,200,-30), 
                                (0,185,0), (0,200,30), (-50,200,0), 
                                
                                # alas de la nave
                                (-20,191,0), (0,110,0), (20,187,0), 
                                (-60,200,80), (-20,200,18), (-60,200,-80), (-20,200,-18), 

                                # ventanas de la nave
                                (70,216,0), (70,200,16), (70,200,-16), (0,216,14),
                                (0,216,-14)
                                
                                ], dtype=np.float32)
        
        self.verticesNaveEscalados = escalamiento(escala, self.verticesOriginales)
        self.verticesRotados_z = rotacion_z(angulo_z, self.verticesNaveEscalados)
        self.verticesRotados_y = rotacion_y(angulo_y, self.verticesRotados_z)
        self.vertices = traslacion(vTraslacion, self.verticesRotados_y)

        self.caras = np.array([
                                # caras de las alas
                                (6,7,3), (7,8,3), (4,9,10), (2,11,12),

                                # caras del cuerpo
                                (0,2,3), (2,3,5), (0,3,4), (3,4,5),
                                (1,2,5), (1,4,5), (0,13,14), (0,13,15), 
                                (13,14,16), (16,4,14), (17,2,15), (2,13,15),

                                # caras de las ventanas
                                (1,16,13), (1,17,13)
                                
                                ], dtype=np.uint32)
        
        # Características para el movimiento de la nave
        self.navePosition = np.array([0, 0, 0], dtype=np.float32)
        self.advance = 0
        self.rotation = np.array([0, 0, 0], dtype=np.float32)
        self.rotate_y = 0

    def draw_nave_faces(self, color):
        glPushMatrix()
        glTranslatef(*self.navePosition)
        glRotatef(self.rotation[1], 0, 1, 0)
        glRotatef(self.rotation[2], 0, 0, 1)
        for i, cara in enumerate(self.caras):
            glColor3fv(color[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.vertices[vertice])
            glEnd()
        glPopMatrix()
    
    def updateVuelo(self):
        self.rotation[1] += np.pi * self.rotate_y
        self.navePosition[0] += self.advance * np.cos(np.radians(self.rotation[1])) * np.cos(np.radians(self.rotation[2]))
        self.navePosition[1] += self.advance * np.sin(np.radians(self.rotation[2]))
        self.navePosition[2] += self.advance * -np.sin(np.radians(self.rotation[1])) * np.cos(np.radians(self.rotation[2]))

class sombraNave():
    def __init__(self, vTraslacion, escala, angulo_y):
        # características para formar la figura de la nave
        self.verticesSombraOriginales = np.array([
                                                (150,0,0), (0,0,-30), (0,0,30), (-50,0,0),
                                                (-60,0,80), (-20,0,18), (-60,0,-80), (-20,0,-18)
                                                ], dtype=np.float32)
        
        self.verticesSombraEscalados = escalamiento(escala, self.verticesSombraOriginales)
        self.verticesSombraRotados = rotacion_y(angulo_y, self.verticesSombraEscalados)
        self.verticesSombra = traslacion(vTraslacion, self.verticesSombraRotados)

        self.carasSombra = np.array([
                                (0,1,2), (1,2,3), (2,4,5), (1,6,7)
                                ], dtype=np.uint32)
        
        self.colorsSombra = np.array([
                                (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)
                                ], dtype=np.float32)
        
        # Características para el movimiento de la nave
        self.sombraPosition = np.array([0, 0, 0], dtype=np.float32)
        self.sombraAdvance = 0
        self.sombraRotation = np.array([0, 0, 0], dtype=np.float32)
        self.sombraRotate_y = 0

    def draw_sombra(self):
        glPushMatrix()
        glTranslatef(*self.sombraPosition)
        glRotatef(self.sombraRotation[1], 0, 1, 0)
        for i, cara in enumerate(self.carasSombra):
            glColor3fv(self.colorsSombra[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesSombra[vertice])
            glEnd()
        glPopMatrix()
    
    def updateMoveSombra(self):
        self.sombraRotation[1] += np.pi * self.sombraRotate_y
        self.sombraPosition[0] += self.sombraAdvance * np.cos(np.radians(self.sombraRotation[1])) * np.cos(np.radians(self.sombraRotation[2]))
        self.sombraPosition[2] += self.sombraAdvance * -np.sin(np.radians(self.sombraRotation[1])) * np.cos(np.radians(self.sombraRotation[2]))

# clases para la creación de los objetos
class Muro():
    def __init__(self, vectorTraslacion, escala, angulo_y):
        self.verticesMuroOriginales = np.array([
                                    (200,-200,0), (200,200,0), (200,-200,1000), (200,200,1000),
                                    (300,-200,0), (300,200,0), (300,-200,1000), (300,200,1000),
                                    ], dtype=np.float32)
        
        self.verticesMuroEscalados = escalamiento(escala, self.verticesMuroOriginales)
        self.verticesMuroRotados = rotacion_y(angulo_y, self.verticesMuroEscalados)
        self.verticesMuro = traslacion(vectorTraslacion, self.verticesMuroRotados)

        self.carasMuro = np.array([
                                (0,1,3), (0,2,3),
                                (4,5,7), (4,6,7),
                                (1,3,5), (5,7,3),
                                (2,3,6), (6,7,3), 
                                (0,1,4), (1,4,5)
                                ], dtype=np.uint32)
        
        self.colorsMuro = np.array([
                                    (0.2, 0.2, 0.2), (0.2, 0.2, 0.2),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.2, 0.2, 0.2), (0.2, 0.2, 0.2)
                                    ], dtype=np.float32)
        
        self.verticesLineasOriginales = np.array([
                                    (200,-200,0), (200,-200,1000), (200,-150,0), (200,-150,1000),
                                    (200,-100,0), (200,-100,1000), (200,-50,0), (200,-50,1000),
                                    (200,0,0), (200,0,1000), (200,50,0), (200,50,1000),
                                    (200,100,0), (200,100,1000), (200,150,0), (200,150,1000),

                                    (200,-200,100), (200,-150,100), (200,-100,100), (200,-50,100),
                                    (200,0,100), (200,50,100), (200,100,100), (200,150,100),

                                    (200,-150,200), (200,-100,200), (200,-50,200),
                                    (200,0,200), (200,50,200), (200,100,200), 

                                    (200,-200,300), (200,-150,300), (200,-100,300), (200,-50,300),
                                    (200,0,300), (200,50,300), (200,100,300), (200,150,300),

                                    (200,-150,400), (200,-100,400), (200,-50,400),
                                    (200,0,400), (200,50,400), (200,100,400),

                                    (200,-200,500), (200,-150,500), (200,-100,500), (200,-50,500),
                                    (200,0,500), (200,50,500), (200,100,500), (200,150,500),

                                    (200,-150,600), (200,-100,600), (200,-50,600),
                                    (200,0,600), (200,50,600), (200,100,600),

                                    (200,-200,700), (200,-150,700), (200,-100,700), (200,-50,700),
                                    (200,0,700), (200,50,700), (200,100,700), (200,150,700),

                                    (200,-150,800), (200,-100,800), (200,-50,800),
                                    (200,0,800), (200,50,800), (200,100,800),

                                    (200,-200,900), (200,-150,900), (200,-100,900), (200,-50,900),
                                    (200,0,900), (200,50,900), (200,100,900), (200,150,900),

                                    (200,150,200), (200,200,200), (300,200,200),
                                    (200,150,400), (200,200,400), (300,200,400),
                                    (200,150,600), (200,200,600), (300,200,600),
                                    (200,150,800), (200,200,800), (300,200,800),

                                    (300,-200,1000), (300,-150,1000), (300,-100,1000), (300,-50,1000),
                                    (300,0,1000), (300,50,1000), (300,100,1000), (300,150,1000)
                                    
                                    ], dtype=np.float32)

        self.verticesLineasEscalados = escalamiento(escala, self.verticesLineasOriginales)
        self.verticesLineasRotados = rotacion_y(angulo_y, self.verticesLineasEscalados)
        self.verticesLineas = traslacion(vectorTraslacion, self.verticesLineasRotados)

        self.Lineas = np.array([
                                (0,1), (2,3), (4,5), (6,7),
                                (8,9), (10,11), (12,13), (14,15),
                                (16,17), (18,19), (20,21), (22,23),
                                (24,25), (26,27), (28,29), (30,31),
                                (32,33), (34,35), (36,37), (38,39),
                                (40,41), (42,43), (44,45), (46,47),
                                (48,49), (50,51), (52,53), (54,55), 
                                (56,57), (58,59), (60,61), (62,63),
                                (64,65), (66,67), (68,69), (70,71), 
                                (72,73), (74,75), (76,77), (78,79),
                                (80,81), (81,82), (83,84), (84,85),
                                (86,87), (87,88), (89,90), (90,91),
                                (1,92), (3,93), (5,94), (7,95),
                                (9,96), (11,97), (13,98), (15,99)
                                ], dtype=np.uint32)
        
        self.colorsLineas = np.array([
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0),
                                    (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)
                                    ], dtype=np.float32)

    def draw_muro_edges(self):
        for i, linea in enumerate(self.Lineas):
            glColor3fv(self.colorsLineas[i])
            glLineWidth(3.0)
            glBegin(GL_LINES)
            for vertice in linea:
                glVertex3fv(self.verticesLineas[vertice])
            glEnd()

    def draw_muro_faces(self):
        for i, cara in enumerate(self.carasMuro):
            glColor3fv(self.colorsMuro[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesMuro[vertice])
            glEnd()

class torreElectrica():
    def __init__(self, vectorTraslacion, escala, angulo_y):
        self.verticesTorreOriginales = np.array([
                                                # primera torre
                                                (50,0,50), (-50,0,50), (-50,0,-50), (50,0,-50),
                                                (20,200,20), (-20,200,20), (-20,200,-20), (20,200,-20),
                                                (25,200,25), (-25,200,25), (-25,200,-25), (25,200,-25),
                                                (25,250,25), (-25,250,25), (-25,250,-25), (25,250,-25),

                                                # segunda torre
                                                (50,0,450), (-50,0,450), (-50,0,350), (50,0,350),
                                                (20,200,420), (-20,200,420), (-20,200,380), (20,200,380),
                                                (25,200,425), (-25,200,425), (-25,200,375), (25,200,375),
                                                (25,250,425), (-25,250,425), (-25,250,375), (25,250,375)
                                                ],dtype=np.float32)
        
        self.verticesTorreEscalados = escalamiento(escala, self.verticesTorreOriginales)
        self.verticesTorreRotados = rotacion_y(angulo_y, self.verticesTorreEscalados)
        self.verticesTorre = traslacion(vectorTraslacion, self.verticesTorreRotados)

        self.carasTorre = np.array([
                                    (0,1,5), (5,4,0), (1,2,5), (2,5,6),
                                    (2,3,6), (6,7,3), (0,3,7), (0,4,7),
                                    (9,10,11), (8,9,11), (13,14,15), (12,13,15),
                                    (8,9,13), (13,12,8), (10,14,13), (9,10,13),
                                    (10,11,15), (14,10,15), (11,15,8), (12,8,15),

                                    (16,17,21), (21,20,16), (17,18,21), (18,21,22),
                                    (18,19,22), (22,23,19), (16,19,23), (16,20,23),
                                    (25,26,27), (24,25,27), (29,30,31), (28,29,31),
                                    (24,25,29), (29,28,24), (26,30,29), (25,26,29),
                                    (26,27,31), (30,26,31), (27,31,24), (28,24,31)

                                    ], dtype=np.uint32)
        
        self.colorsTorre = np.array([
                                    (0,0,0), (0,0,0), (0,0,0), (0,0,0), 
                                    (0,0,0), (0,0,0), (0,0,0), (0,0,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0),

                                    (0,0,0), (0,0,0), (0,0,0), (0,0,0), 
                                    (0,0,0), (0,0,0), (0,0,0), (0,0,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0)
                                    ], dtype=np.float32)
        
        self.verticesRayosOriginales = np.array([
                                        # rayo 1
                                        (0,225,0), (0,245,20), (0,235,80), (0,245,100), 
                                        (0,225,130), (0,250,190), (0,210,230), (0,230,260), 
                                        (0,220,280), (0,230,290), (0,220,290), (0,250,340), 
                                        (0,250,390), (0,225,390), (0,225,400),

                                        # rayo 2
                                        (0,225,0), (10,205,50), (-10,235,60), (5,205,100), 
                                        (10,225,120), (10,200,120), (5,230,160), (5,230,200), 
                                        (5,220,210), (5,200,250), (0,230,290), (0,240,330), 
                                        (-10,250,340), (-10,230,390), (-10,225,400),

                                        # rayo 3
                                        (0,225,0), (10,250,10), (-10,265,40), (5,235,90), 
                                        (10,225,110), (10,210,120), (5,240,190), (5,210,210), 
                                        (5,220,210), (5,250,230), (0,250,248), (0,220,270), 
                                        (-10,230,300), (-10,210,350), (-10,220,400),
                                    ], dtype=np.float32)

        self.verticesRayosEscalados = escalamiento(escala, self.verticesRayosOriginales)
        self.verticesRayosRotados = rotacion_y(angulo_y, self.verticesRayosEscalados)
        self.verticesRayos = traslacion(vectorTraslacion, self.verticesRayosRotados)
        
        self.lineasRayos = np.array([(0,1), (1,2), (2,3), (3,4), 
                                    (4,5), (5,6), (6,7), (7,8), 
                                    (8,9), (9,10), (10,11), (11,12), 
                                    (12,13), (13,14),
                                    
                                    (15,16), (16,17), (17,18), (18,19),
                                    (19,20), (20,21), (21,22), (22,23),
                                    (23,24), (24,25), (25,26), (26,27),
                                    (27,28), (28,29),

                                    (30,31), (31,32), (32,33), (33,34),
                                    (34,35), (35,36), (36,37), (37,38),
                                    (38,39), (39,40), (40,41), (41,42),
                                    (42,43), (43,44)
                                    ], dtype=np.uint32)
        
        self.colorsRayos = np.array([
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0),
                                    (1,1,0), (1,1,0),

                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0),
                                    (1,1,0), (1,1,0),

                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0),
                                    (1,1,0), (1,1,0)
                                    ], dtype=np.float32)
        
    def draw_rayo(self):
        glPushMatrix()
        glTranslatef(random.randint(0,10), random.randint(-25,25), random.randint(0,10))
        for i, linea in enumerate(self.lineasRayos):
            glColor3fv(self.colorsRayos[i])
            glLineWidth(3.0)
            glBegin(GL_LINES)
            for vertice in linea:
                glVertex3fv(self.verticesRayos[vertice])
            glEnd()
        glPopMatrix()

    def draw_torre(self):
        for i, cara in enumerate(self.carasTorre):
            glColor3fv(self.colorsTorre[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesTorre[vertice])
            glEnd()

class Tanque():
    def __init__(self, vectorTraslacion, escala, angulo_y):
        self.verticesTanqueOriginales = np.array([
                                                # cuerpo de la torreta
                                                (25,0,25), (-25,0,25), (-25,0,-25), (25,0,-25),
                                                (15,50,15), (-15,50,15), (-15,50,-15), (15,50,-15),
                                                # base cañon
                                                (0,20,15), (0,30,15), (0,20,-15), (0,30,-15),
                                                (-30,20,15), (-30,30,15), (-30,20,-15), (-30,30,-15),
                                                # cañon
                                                (-30,20,5), (-30,30,5), (-30,20,-5), (-30,30,-5),
                                                (-80,20,5), (-80,30,5), (-80,20,-5), (-80,30,-5),
                                                # base de la torreta
                                                (50,0,-35), (50,0,35), (-50,0,-35), (-50,0,35),
                                                (60,-21,-35), (60,-21,35), (-60,-21,-35), (-60,-21,35),
                                                (50,-41.7,-35), (50,-41.7,35), (-50,-41.7,-35), (-50,-41.7,35)
                                                ],dtype=np.float32)
        
        self.verticesTanqueEscalados = escalamiento(escala, self.verticesTanqueOriginales)
        self.verticesTanqueRotados = rotacion_y(angulo_y, self.verticesTanqueEscalados)
        self.verticesTanque = traslacion(vectorTraslacion, self.verticesTanqueRotados)

        self.carasTanque = np.array([
                                    # cuerpo de la torreta
                                    (0,1,5), (5,4,0), (1,2,5), (2,5,6),
                                    (2,3,6), (6,7,3), (0,3,7), (0,4,7),
                                    (4,5,6), (6,7,4),
                                    
                                    # base cañon
                                    (12,13,15), (15,14,12), (8,9,13), (13,12,8), 
                                    (12,14,8), (8,10,14), (14,15,10), (10,11,15), 
                                    (15,13,9), (9,11,15),

                                    # cañon
                                    (20,21,23), (23,22,20), (16,17,21), (21,20,16), 
                                    (20,22,16), (16,18,22), (22,23,18), (18,19,23), 
                                    (23,21,17), (17,19,23),

                                    # base torreta
                                    (24,25,26), (25,26,27), (25,24,29), (29,24,28),
                                    (27,26,30), (30,31,27), (30,28,24), (24,26,30), 
                                    (27,31,25), (25,31,29), (29,32,33), (28,32,29),
                                    (28,32,34), (34,30,28), (31,30,34), (31,34,35),
                                    (31,35,33), (33,31,29)
                                    ], dtype=np.uint32)
        
        self.colorsTanque = np.array([
                                    (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3),
                                    (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3),  
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    # base torreta
                                    (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                                    (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3),
                                    (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3),
                                    (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3), (0.3, 0.3, 0.3),
                                    (0.3, 0.3, 0.3), (0.3, 0.3, 0.3)
                                    ], dtype=np.float32)
        
        self.verticesBalaOriginales = np.array([(-10,20.5,4.5), (-10,29.5,4.5), (-10,20.5,-4.5), (-10,29.5,-4.5),
                                                (10,20.5,4.5), (10,29.5,4.5), (10,20.5,-4.5), (10,29.5,-4.5)
                                                ], dtype=np.float32)
        
        self.verticesBalaEscalados = escalamiento(escala, self.verticesBalaOriginales)
        self.verticesBalaRotados = rotacion_y(angulo_y, self.verticesBalaEscalados)
        self.verticesBala = traslacion(vectorTraslacion, self.verticesBalaRotados)
        
        self.carasBala = np.array([(0,1,2), (1,2,3), (0,1,5), (4,5,0),
                                      (0,4,2), (4,6,2), (2,6,7), (7,2,3),
                                      (1,3,7), (1,5,7), (5,6,7), (4,5,6)], dtype=np.uint32)
        
        self.colorsBala = np.array([(1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    (1,1,0), (1,1,0), (1,1,0), (1,1,0), 
                                    ], dtype=np.float32)
        
        self.balaPosition = 0
        self.balaAngulo_y = angulo_y

    def disparo_tanque(self):
        glPushMatrix()
        glTranslatef(self.balaPosition * np.cos(self.balaAngulo_y),0,self.balaPosition * np.sin(self.balaAngulo_y))
        for i, cara in enumerate(self.carasBala):
            glColor3fv(self.colorsBala[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesBala[vertice])
            glEnd()
        glPopMatrix()

    def draw_tanque(self):
        for i, cara in enumerate(self.carasTanque):
            glColor3fv(self.colorsTanque[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesTanque[vertice])
            glEnd()

class Misiles():
    def __init__(self, vectorTraslacion, escala):
        self.verticesMisilOriginales = np.array([
                                                (10,-200,10), (10,-200,-10), (-10,-200,-10), (-10,-200,10),
                                                (10,-50,10), (10,-50,-10), (-10,-50,-10), (-10,-50,10),
                                                (12,-50,12), (12,-50,-12), (-12,-50,-12), (-12,-50,12),
                                                (7,-20,7), (7,-20,-7), (-7,-20,-7), (-7,-20,7),
                                                (0,0,0), (10,-200,0), (0,-200,-10), (-10,-200,0),
                                                (0,-200,10), (10,-130,0), (0,-130,-10), (-10,-130,0),
                                                (0,-130,10), (30,-200,0), (0,-200,-30), (-30,-200,0),
                                                (0,-200,30)
                                                ], dtype=np.float32)  

        self.verticesMisilEscalados = escalamiento(escala, self.verticesMisilOriginales)
        self.verticesMisil = traslacion(vectorTraslacion, self.verticesMisilEscalados)

        self.carasMisil = np.array([
                                    # cuerpo misil
                                    (0,1,2), (0,2,3), (0,3,4), (3,4,7),
                                    (2,3,7), (6,7,2), (1,2,6), (6,7,1),
                                    # cabeza misil
                                    (4,5,1), (0,1,4), (8,9,10), (10,11,8),
                                    (8,12,15), (8,11,15), (11,10,14), (14,15,11),
                                    (9,10,14), (13,14,9), (8,9,13), (13,12,8),
                                    (12,15,16), (14,15,16), (13,14,16), (12,13,16),
                                    # alas misil
                                    (17,21,25), (18,22,26), (19,23,27), (20,24,28)
                                    ], dtype=np.uint32)
        
        self.colorMisil = np.array([
                                    # cuerpo misil
                                    (0.2, 0.2, 0.2), (0.2, 0.2, 0.2), (0.2, 0.2, 0.2), (0.2, 0.2, 0.2),
                                    (0.2, 0.2, 0.2), (0.2, 0.2, 0.2), (0.2, 0.2, 0.2), (0.2, 0.2, 0.2),
                                    # cabeza misil
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0),
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0),
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0),
                                    # alas misil
                                    (1.0, 1.0, 1.0), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0)
                                    ], dtype=np.float32)
        
        self.verticesSeñalOriginales = np.array([
                                                (10,0,10), (10,0,-10), (-10,0,-10), (-10,0,10),
                                                (20,-0.1,20), (20,-0.1,-20), (-20,-0.1,-20), (-20,-0.1,20), 
                                                (30,-0.2,30), (30,-0.2,-30), (-30,-0.2,-30), (-30,-0.2,30), 
                                                (40,-0.3,40), (40,-0.3,-40), (-40,-0.3,-40), (-40,-0.3,40),
                                                (40,-300,40), (40,-300,-40), (-40,-300,-40), (-40,-300,40)
                                                ], dtype=np.float32)
        
        self.verticesSeñalEscalados = escalamiento(escala, self.verticesSeñalOriginales)
        self.verticesSeñal = traslacion(vectorTraslacion, self.verticesSeñalEscalados)

        self.carasSeñal = np.array([
                                    (0,1,2), (2,3,0), (4,5,6), (6,7,4),
                                    (8,9,10), (10,11,8), (12,13,14), (14,15,12),
                                    (14,15,18), (18,19,15), (16,15,12), (15,16,19),
                                    (13,17,18), (13,18,14), (16,17,13), (12,13,16)
                                    ], dtype=np.uint32)

        self.colorSeñal = np.array([
                                    (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (1.0, 1.0, 0.0), (1.0, 1.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 1.0, 0.0), (1.0, 1.0, 0.0),
                                    (0.0, 0.0, 1.0), (0.0, 0.0, 1.0), (0.0, 0.0, 1.0), (0.0, 0.0, 1.0), 
                                    (0.0, 0.0, 1.0), (0.0, 0.0, 1.0), (0.0, 0.0, 1.0), (0.0, 0.0, 1.0)
                                    ], dtype=np.float32)

        self.misilPosition = 0

    def draw_misil(self):
        glPushMatrix()
        glTranslatef(0,self.misilPosition,0)
        for i, cara in enumerate(self.carasMisil):
            glColor3fv(self.colorMisil[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesMisil[vertice])
            glEnd()
        glPopMatrix()
    
    def draw_señal(self):
        for i, cara in enumerate(self.carasSeñal):
            glColor3fv(self.colorSeñal[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesSeñal[vertice])
            glEnd()

class Aros():
    def __init__(self, vectorTraslacion, escala, angulo_y, angulo_z):
        self.verticesArosOriginales = np.array([
                                                (30, 0, 550), (30, 385, 385), (30, 550, 0), (30, 385, -385),
                                                (30, 0, -550), (30, -385, -385), (30, -550, 0), (30, -385, 385),
                                                (-30, 0, 550), (-30, 385, 385), (-30, 550, 0), (-30, 385, -385),
                                                (-30, 0, -550), (-30, -385, -385), (-30, -550, 0), (-30, -385, 385), 
                                                (30, 0, 500), (30, 335, 335), (30, 500, 0), (30, 335, -335),
                                                (30, 0, -500), (30, -335, -335), (30, -500, 0), (30, -335, 335),
                                                (-30, 0, 500), (-30, 335, 335), (-30, 500, 0), (-30, 335, -335),
                                                (-30, 0, -500), (-30, -335, -335), (-30, -500, 0), (-30, -335, 335)
                                                ], dtype=np.float32)
        
        self.verticesArosSombraOriginales = np.array([
                                                    (-30, 0, 550), (30, 0, 550), (30, 0, -550), (-30, 0, -550)
                                                    ], dtype=np.float32)
        
        self.verticesArosEscalados = escalamiento(escala, self.verticesArosOriginales)
        self.verticesArosRotados_z = rotacion_z(angulo_z, self.verticesArosEscalados)
        self.verticesArosRotados_y = rotacion_y(angulo_y, self.verticesArosRotados_z)
        self.verticesAros = traslacion(vectorTraslacion, self.verticesArosRotados_y)

        self.verticesArosSombraEscalados = escalamiento(escala, self.verticesArosSombraOriginales)
        self.verticesArosSombraRotados_y = rotacion_y(angulo_y, self.verticesArosSombraEscalados)
        self.verticesSombraAros = traslacion((vectorTraslacion[0],0,vectorTraslacion[2]),self.verticesArosSombraRotados_y)

        self.carasAros = np.array([
                                    (0,1,16), (1,16,17), (1,2,17), (2,17,18),
                                    (2,3,18), (18,19,3), (3,4,19), (4,19,20),
                                    (4,5,20), (5,20,21), (5,6,21), (6,21,22),
                                    (6,7,22), (7,22,23), (7,0,23), (0,23,16),
                                    (8,9,24), (9,24,25), (9,10,25), (10,25,26),
                                    (10,11,26), (26,27,11), (11,12,27), (12,27,28),
                                    (12,13,28), (13,28,29), (13,14,29), (14,29,30),
                                    (14,15,30), (15,30,31), (15,8,31), (8,31,24),
                                    (0,1,8), (8,9,1), (1,2,9), (9,10,2),
                                    (2,3,10), (10,11,3), (3,4,11), (11,12,4),
                                    (4,5,12), (12,13,5), (5,6,13), (13,14,6),
                                    (6,7,14), (14,15,7), (7,0,15), (15,8,0),
                                    (16, 17, 24), (24, 25, 17), (17, 18, 25), (25, 26, 18),
                                    (18, 19, 26), (26, 27, 19), (19, 20, 27), (27, 28, 20),
                                    (20, 21, 28), (28, 29, 21), (21, 22, 29), (29, 30, 22),
                                    (22, 23, 30), (30, 31, 23), (23, 16, 31), (31, 24, 16)
                                    ], dtype=np.uint32)
        
        self.carasArosSombra = np.array([
                                        (0,1,2), (2,3,0)
                                        ], dtype=np.uint32)
        
        self.colorAros = np.array([
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0),
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), 
                                    (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 0.0)
                                    ], dtype=np.float32)
        
        self.colorArosSombra = np.array([
                                        (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)
                                        ], dtype=np.float32)

    def draw_Aros(self):
        for i, cara in enumerate(self.carasAros):
            glColor3fv(self.colorAros[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesAros[vertice])
            glEnd()

    def draw_Aros_Sombra(self):
        for i, cara in enumerate(self.carasArosSombra):
            glColor3fv(self.colorArosSombra[i])
            glBegin(GL_TRIANGLES)
            for vertice in cara:
                glVertex3fv(self.verticesSombraAros[vertice])
            glEnd()

class Señal():
    def __init__(self, vectorTraslacion, escala, angulo_y):
        self.verticesSeñalOriginales = np.array([
                                                (150,-0.1,0), (-50,-0.1,0), (-150,-0.1,-100),
                                                (150,-0.1,0), (-50,-0.1,0), (-150,-0.1,100)
                                                ], dtype=np.float32)

        self.verticesSeñalRotados = rotacion_y(angulo_y,self.verticesSeñalOriginales)
        self.verticesSeñalEscalados = escalamiento(escala, self.verticesSeñalRotados)
        self.verticesSeñal = traslacion(vectorTraslacion, self.verticesSeñalEscalados)

        self.carasSeñal = np.array([
                                    (0,1,2), (3,4,5)
                                    ], dtype=np.uint32)
        
    def draw_señal(self):
        glColor3f(0.5,0.5,1.0)
        glBegin(GL_TRIANGLES)
        for cara in self.carasSeñal:
            for vertice in cara:
                glVertex3fv(self.verticesSeñal[vertice])
        glEnd()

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
sombraLider = sombraNave((0, 0, 0), 1/3, 0)

nave2 = Nave((-150/3, 0, 160/3), 1/3, 0, 0)
sombra2 = sombraNave((-150/3, 0, 160/3), 1/3, 0)

nave3 = Nave((-150/3, 0, -160/3), 1/3, 0, 0)
sombra3 = sombraNave((-150/3, 0, -160/3), 1/3, 0)

# objetos
muro1 = Muro((0, 200/3, -400), 1/3, -np.pi/2)
muro2 = Muro((-333, 200/3, -400), 1/3, -np.pi/2)
torre = torreElectrica((500, 0, -200), 1, 0)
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