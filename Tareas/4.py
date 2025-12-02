# Tarea 4:
# Pide al usuario que intriduzca un número positivo.
# Mientras escriba un número negativo o cero, sigue pidiéndolo.
# Cuando finalmente escriba uno positivo, muestra: "¡Eskerrik Asko!".

while True:
    num = int(input("Introduce un numero positivo "))
    if num < 0 or num == 0:
        print ("Error, Introduce un numero positivo ")
    else:
        break
