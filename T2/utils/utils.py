import numpy as np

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