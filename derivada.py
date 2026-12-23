from pendiente import pendiente

def g(x):
    return x ** 2

for h in [1, 0.1, 0.01, 0.001]:
    print(h, pendiente(3, g(3), 3 + h, g(3 + h)))