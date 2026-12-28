def sumar(u, v):
    return [u[0] + v[0], u[1] + v[1]]

def escalar(k, u):
    return [k * u[0], k * u[1]]
def producto_punto(u, v):
    return u[0] * v[0] + u[1] * v[1]

def longitud(u):
    return producto_punto(u, u) ** 0.5
def matriz_por_vector(m, v):
    resultado = []
    for fila in m:
        resultado.append(producto_punto(fila, v))
    return resultado    


def matriz_por_matriz(a, b):
    resultado = []
    for i in range(len(a)):
        fila = []
        for j in range(len(b[0])):
            suma = 0
            for k in range(len(b)):
                suma = suma + a[i][k] * b[k][j]
            fila.append(suma)
        resultado.append(fila)
    return resultado    