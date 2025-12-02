# Tarea 3:
# COMO un estudiante de matemáticas, QUIERO imprimir todos los números de 0 a 99
# excluyendo (10, 20, 30, 40, 50, 60, 70, 80, 90).

respuesta = 0
while respuesta <= 99:
    if respuesta not in (10,20,30,40,50,60,70,80,90):
        print(respuesta)
        respuesta += 1
    else:
        respuesta += 1
        pass

    