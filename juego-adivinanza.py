import random


numero_secreto = random.randint(1,101)
cant_intentos = 0
cant_max = 5
adivinado = False 
respuesta = str(numero_secreto)

print("Bienvenido al juego de adivinal el numero secreto")

while not adivinado:
    if not cant_intentos < cant_max:
        print('Game Over, el numero era: ' + respuesta)
        break
    
    entrada = input("Introduce un numero del 0 al 99: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicidades has adivinado el numero secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")

    cant_intentos += 1


