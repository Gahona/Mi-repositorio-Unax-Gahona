"""
Animar a tu equipo de ventas!

Por ejemplo, ventas diarias de los ultimos 7 dias = [3, 14, 7, 8, 10, 13, 16]

Si en un dia particular, la venta es superior a 10, mostrar un mensaje de 'bonus' al usuario. 'Buen trabajo, conseguirás un bonus para la venta de este dia.

Si la venta total es menor < de 50, mostrar un mensaje de ánimo al vendedor.
"""

ventas_diarias = [3, 14, 7, 8, 10, 13, 16]
venta = input("Dime que tal ha ido el dia de hoy? ")
total = 0
#Agregar un dia a la lista
ventas_diarias.append(venta)

#Quitar el numero que esta en la posicion 3 
del ventas_diarias[2]

for i in ventas_diarias:
    print(f"Hoy han habido {ventas_diarias} ventas ")
    if ventas_diarias > 10:
        print("Buen trabajo, conseguirás un bonus para la venta de este dia.")
    total = total + i
if total < 50:
    print("Animo, la proxima semana sera mejor")