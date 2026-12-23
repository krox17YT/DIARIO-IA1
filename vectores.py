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