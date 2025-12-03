"""
Tienes los gastos al dia en: comida (45 euros), transporte (10,99 euros) y entretenimiento (15 euros). Calcular el total de todos los gastos.

Modificar el programa:

Si hay 5 alumnos en clase que gastan lo mismo, cual es el gasto total.
Preguntar al usuario por el numero de alumnos, y mostrar el total con este valor. Todos gastan igual.
Si el gasto total es superior a 100, mostrar un mensaje apropriado. Se es mayor a 200, darles un consejo de ahorro.
"""
comida = 24 
transporte = 10.99
entretenimiento = 15

resultado = comida + transporte + entretenimiento
#print(resultado)
alumnos = int(input("Cuantos alumnos hay? "))
print(f" En total los {alumnos} has gastado {resultado * alumnos}")

if resultado * alumnos > 200:
    print("Has gastado demasiado, tienes que ahorrar más")
elif resultado * alumnos > 100:
    print("Muy bien los gastos son adecuados, sigue asi!")