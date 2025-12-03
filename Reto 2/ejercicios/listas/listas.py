#lista simple de numeros
notas = [3, 6, True,  2, "Hola"]

# print(notas[0])
# print(notas[1])

# #lista de datos mixtos
# mixtos = [2, 'perro', True ]
# print(mixtos[2])

# # cuenta cuantos elementos hay en la lista
# print (len(notas))
# # cambiar el valor de la posicion 2
# notas[2]="Heloooo"
# #imprime toda la lista 
# print(notas)

# mutable = []
# no mutable = ()


# for n in notas:
#     if n == 6:
#         print("N is 6")
#     else :
#         print (f"N is {n}")


# frutas = ['manzana', 'mango', 'cereza', 'piña', 'melón', 'sandía']
# print (frutas[0])
# print (frutas[len(frutas)])

# frutas.append("cereza")
# frutas.insert(2, "NUEVA FRUTA")
# frutas.remove("Kiwi")
# frutas = []

# if "kiwi" in frutas:
#     print("Si, esta en la lista")


alumnos = ['juan', 'aimar', 'yeling', 'andoni', 'perú' ]
# print(f"Hola, dime si {0} ha venido a clase hoy? ")

# alumno1 = input ("{0}, ha venido a clase hoy?")
# alumno2 = input ("{alumnos1}, ha venido a clase hoy?")
# alumno3 = input ("{2}, ha venido a clase hoy?")
# alumno4 = input ("{3}, ha venido a clase hoy?")
# alumno5 = input ("{4}, ha venido a clase hoy?")
# respuesta = (alumno1 + alumno2 + alumno3 + alumno4 + alumno5)
# resultado = print(f"Entonces en total an venido {respuesta}")


# crear el contador para almacenar los alumnos que han acudido a clase
contador = 0 
# hacer una condicional para poder preguntar los datos de los alumnos
respuesta0  = input(f"{alumnos [0]} ha venido a clase? (Si/No)")
if respuesta0 == "si":
    contador = contador + 1

respuesta1 = input(f"{alumnos [1]} ha venido a clase? (Si/No)")
if respuesta1 == "si":
    contador = contador + 1

respuesta2 = input(f"{alumnos [2]} ha venido a clase? (Si/No)")
if respuesta2 == "si":
    contador = contador + 1

respuesta3 = input(f"{alumnos [3]} ha venido a clase? (Si/No)")
if respuesta3 == "si":
    contador = contador + 1

respuesta4 = input(f"{alumnos [4]} ha venido a clase? (Si/No)")
if respuesta4 == "si":
    contador = contador + 1

# Mostrar la respuesta del programa 
if contador == 0:
    print (f"No ha venido ningun alumno")
elif contador == 5 :
    print("Todos han venido a clase")
else:
    print(f"Entonces han venido {contador} ")


    