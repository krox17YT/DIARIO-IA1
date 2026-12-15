import random

secreto = random.randint(1, 10)

while True:
    intento = int(input("Adivina (1-10): "))

    if intento < secreto:
        print("Muy bajo")
    elif intento > secreto:
        print("Muy alto")
    else:
        print("Correcto")
        break