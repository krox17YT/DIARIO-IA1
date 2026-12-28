from vectores import longitud, matriz_por_matriz, matriz_por_vector, producto_punto, sumar, escalar

def test_sumar():
    assert sumar([2, 5], [4, 1]) == [6, 6]

def test_escalar():
    assert escalar(3, [2, 5]) == [6, 15]
def test_producto_punto():
    assert producto_punto([2, 5], [4, 1]) == 13
    assert producto_punto([2, 3], [-3, 2]) == 0

def test_longitud():
    assert longitud([3, 4]) == 5  
def test_matriz_por_vector():
    assert matriz_por_vector([[1, 2], [3, 4]], [5, 6]) == [17, 39]
    assert matriz_por_vector([[0, 1], [1, 0]], [2, 8]) == [8, 2]
def test_rotacion():
    assert matriz_por_vector([[0, -1], [1, 0]], [3, 1]) == [-1, 3]
    assert producto_punto([3, 1], [-1, 3]) == 0
def test_matriz_por_matriz():
    assert matriz_por_matriz([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    assert matriz_por_matriz([[0, -1], [1, 0]], [[0, -1], [1, 0]]) == [[-1, 0], [0, -1]]