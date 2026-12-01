from fracciones import simplificar, porcentaje, sumar_fracciones

def test_simplificar():
    assert simplificar(18, 24) == (3, 4)

def test_porcentaje():
    assert porcentaje(12, 80) == 15

def test_sumar():
    assert sumar_fracciones(3, 4, 1, 6) == (11, 12)