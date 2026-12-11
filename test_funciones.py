from funciones import lineal

def test_lineal():
    assert lineal(2, 1, 3) == 7
    assert lineal(2, 1, 0) == 1