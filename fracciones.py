from math import gcd

def simplificar(num, den):
    g = gcd(num, den)
    return num // g, den // g

def porcentaje(parte, total):
    return parte * 100 / total

def sumar_fracciones(a, b, c, d):
    num = a * d + c * b
    den = b * d
    return simplificar(num, den)

def descuento(precio, pct):
    return precio - precio * pct / 100
