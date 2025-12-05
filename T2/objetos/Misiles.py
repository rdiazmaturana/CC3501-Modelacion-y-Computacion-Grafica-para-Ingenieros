from OpenGL.GL import *
import numpy as np
from utils.utils import *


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