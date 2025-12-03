print('Hola, te voy a calcular la conversion de grados celsius(C) a grados Fahrenheit (F) ')
accion = input('Escribir "c" para calcular Grados Celcius, escribir "f" para calcular Grados Fahrenheit ')
if accion == 'c': #Calcualr celcius

    f = float(input('Introducir la temperatura en Fahrenheit: '))
    celcius = (f - 32) * 0.5556 
    print(f'La temperatura en Celsius es: {celcius}')
elif accion == 'f': #Calcualr Fahrenheit 

    c = float(input('Introducir al temperatura en Celcius '))
    Fahrenheit = (c * 1.8) + 32
    print(f'La temperatura en Fahrenheit es: {Fahrenheit }')

else: print('Error, dime una opcion valida(c o f )')