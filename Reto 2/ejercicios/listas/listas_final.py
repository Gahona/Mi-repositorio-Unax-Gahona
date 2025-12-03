alumnos = ['juan', 'aimar', 'yeling', 'andoni', 'perú']
contador = 0
hay_error = False  # Variable que indica si hubo algún error

for i in range(5):
    respuesta = input(f"{alumnos[i]}, ha venido a clase? (Si/No): ")
    
    if respuesta == "si":
        contador = contador + 1
    elif respuesta != "no":  # Si NO es "no", entonces es inválida
        hay_error = True

# Después del bucle
if hay_error:
    print("Error: alguna respuesta fue inválida")
elif contador == 0:
    print("No ha venido ningún alumno")
elif contador == 5:
    print("Todos han venido a clase")
else:
    print(f"Entonces han venido {contador}")