from OpenGL.GL import *
import numpy as np
from utils.utils import *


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
