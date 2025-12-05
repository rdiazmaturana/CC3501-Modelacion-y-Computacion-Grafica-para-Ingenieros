from OpenGL.GL import *
import numpy as np
from utils.utils import *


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