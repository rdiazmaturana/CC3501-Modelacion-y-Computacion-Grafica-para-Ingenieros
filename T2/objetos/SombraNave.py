from OpenGL.GL import *
import numpy as np
from utils.utils import *


class SombraNave():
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