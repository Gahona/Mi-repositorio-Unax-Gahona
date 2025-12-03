alumnos = ['juan', 'aimar', 'yeling', 'andoni', 'perú' ]
contador = 0 

# empieza desde 0 hasta 2 
for i in range (5):
    respuesta = input(f"{alumnos[i]}, ha venido a clase? ")
    if respuesta == "si":
        contador = contador + 1 
    if contador == 0:
        print("No ha ido nadie a clase")
    elif contador == 5:
        print("Todos los alumnos han ido a clase")


    