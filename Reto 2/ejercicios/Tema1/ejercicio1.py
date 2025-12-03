#Pedir la cantidad de productos 
camiseta = 10.5 
pantalon = 3 
#Mensaje de boenvenida
print ('Hola, Bienvenidoa Zara')

#Pedir al usuario la cantidad de camisetas
cantidad = int(input('Dime cuantas camisetas Quieres, la unidad a 10,5 € '))
resultadoCamiseta = cantidad * camiseta

#Pedir al usuario la cantidad de pantalones
cantidad = int(input('Dime cuantos pantalones Quieres, la unidad a 3 €' ))
resultadoPantalon = cantidad * pantalon
# Decir al usuario la cantidad que va a costar la oompra
total = resultadoCamiseta + resultadoPantalon
print(f'El total de la compra sera de {total}')