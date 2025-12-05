from OpenGL.GL import *
import numpy as np
from utils.utils import *
import random


class TorreElectrica():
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