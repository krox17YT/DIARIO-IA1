from potencias import potencia, distancia

def test_potencia():
    assert potencia(2, 3) == 8
    assert potencia(8, 2) == 64

def test_distancia():
    assert distancia(3, 4) == 5
def test_distancia_2():
    assert distancia(5, 12) == 13