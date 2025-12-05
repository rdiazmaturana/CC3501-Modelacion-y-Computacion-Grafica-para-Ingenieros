from OpenGL.GL import *
import numpy as np
from utils.utils import *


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