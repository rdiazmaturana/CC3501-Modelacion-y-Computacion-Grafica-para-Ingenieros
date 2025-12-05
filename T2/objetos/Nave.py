from OpenGL.GL import *
import numpy as np
from utils.utils import *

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