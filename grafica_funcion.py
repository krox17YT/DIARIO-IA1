import matplotlib.pyplot as plt
from funciones import lineal

xs = list(range(-5, 6))
ys = [lineal(2, 1, x) for x in xs]
cuadrado = [x ** 2 for x in xs]

plt.plot(xs, ys, label="2x + 1")
plt.plot(xs, cuadrado, label="x al cuadrado")
plt.legend()
plt.grid()
plt.savefig("funciones.png")
plt.show()