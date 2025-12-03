print("Adivina el numero que esta entre el 1 y el 10")

# primer intento
numero_uno = int(input("Ingrese el primer numero: "))
if numero_uno == 9:
    print("Felicidades eres un ganador")
    exit()
else:
    print("Lo siento, no adivinaste el numero")
    print("Intenta de nuevo")

# segundo intento
numero_dos = int(input("Ingrese el segundo numero: "))
if numero_dos == 9:
    print("Felicidades, adivinaste el numero")
    exit()
else:
    print("Lo siento, no adivinaste el numero nuevamente")
    print("Intenta una ultima vez")

# tercer intento
numero_tres = int(input("Ingrese el tercer numero: "))
if numero_tres == 9:
    print("Felicidades, adivinaste el numero")
else:
    print("Lo siento, te quedaste sin intentos")
    print("El numero en el que estaba pensando era el 9")
