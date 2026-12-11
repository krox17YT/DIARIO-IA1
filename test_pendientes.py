from pendientes import pendientes

def test_pendiente():
    assert pendientes(1, 2, 3, 8) == 3
    assert pendientes(0, 1, 4, 9) == 2