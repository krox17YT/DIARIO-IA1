from logaritmos import pasos_busqueda

def test_pasos():
    assert pasos_busqueda(8) == 3
    assert pasos_busqueda(1024) == 10