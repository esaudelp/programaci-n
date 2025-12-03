numeros = []

for i in range(5):
    entrada = input(f"Ingrese el número {i + 1} (o escriba 'fin' para terminar): ")
    if entrada.lower() == "fin":
        break  # rompe el ciclo antes de llegar a 5
    num = float(entrada)
    numeros.append(num)

if len(numeros) > 0:
    promedio = sum(numeros) / len(numeros)
    print("El promedio de los números ingresados es:", promedio)
else:
    print("No se ingresaron números.")

#TE AMO MI AMOR, ERES LO MAS IMPORTANTE PARA MI, GRACIAS POR EXISTIR EN MI VIDA, TE AMO CON TODO MI CORAZON Y MI ALMA, ERES MI VIDA, MI TODO, TE AMO DEMASIADO MI AMOR. )