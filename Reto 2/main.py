print('Hola Mundo') #Esto es un comentario

# Asignar una variable
libro = 'El programados pragmatico ' 

# Para poner numeros no hace falta comillas simples
entero = 100
decimal = 1.9834

# Booleanos 
autorizado = True 
intruso = False

# hacer una lista 
# print ('LISTAS ')

# Pedir el numero x , (te da el numero que esta en esa posicion)
números = [23, 5, 65, 34, 23, 654, 7868, 86]
# print (números [0])

# Tambien se puede hacer con texto y con datos mixtos
# Para poner texto las comillas simples son necesarias ''

animales = ['gato', 'perro', 'coballa', 'caballo']
# print (animales [2])

datosMixtos = ['texto', 58, True, ['Lista dentro de otra Lista']]
# print (datosMixtos [3])

#Mapas, objetos o Diccionarios
# ejmplo de llaves
jugadores = {

    10 : 'Messi',
    7 : 'Cristiano Ronaldo' 
}
#Para acceder a cualquiera de las llaves
# print (jugadores[7])
#Ejemplo con Paises
paises = {

    'ES' : 'España',
    'AS' : 'Argentina',
    'MX' : 'Mexico'

}
# seleccionar 1 pais
# print (paises['ES'])
# Esto tambien se puede hacer con textos por ejemplo, Una base de datos de correos
emails=  {
    'Juan' : 'jaunperez@gamil.com',
    'Emilia' : 'emiliasanz@gmail.com',
    'Alberto' : 'albertogarcia@gmail.com'
}
# print (emails['Juan'])

#CONSTANTES
# se determina una cantidad que no se puede cambiar
PI = 3.14159265359

# OPERADORES
# print ('OPERADORES')

#aritmeticos
#print ('aritmeticos')
#print ( 1 + 1 )     # SUMAR
#print ( 1 - 1 )     # RESTAR
#print ( 10 * 2 )    # MULTIPLICAR
#print ( 10 / 2 )    # DIVIDIR          

# comparativos 
# print ('comparativos')
# print (3 == 3)    # comapra si son iguales
# print (4 == 3)    # si no lo soj aparecera un falso en pantalla
# print ( 4 == '4') # NO se pueden poner comillas par definir el valor
# print (4 != 5)    # para decir que 4 no es igual a 5
# print (4 >= 6)    # comparar si numero 1 es mayorer o igual
# print (4 < 6)     # comparar si numero 1 es  menor  

# OPERADORES DE IDENTIDAD sirve para comparar variables 
# print (entero is entero) # comapra si son la misma variable 

#OPERADORES LOGICOS  AND y OR 

#print (true and true )    # true
#print (true and False )   # False
#print (False and true )   # False
#print (False and False )  # False

#print (true or true )     # true
#print (true or False )    # true
#print (False or true )    # true
#print (False or False )   # False

#CONDICIONALES 
#print ('CONDICIONALES')

#si cambiamos esto la respuesta sera distinta 
autorizado = True

#comparar booleanos
if autorizado:
        print ('Puede ingresar')
else: 
        print ('No puede Ingresar')

#Comparar numeros 
entero = 100

if entero == 99:
        print ('Es 99')
elif entero == 100:
        print ('Es 100')
else:
        print ('No es 99 ni 100')

#Comparar colores

color = 'amarillo'

match color:
    case 'verde':
        print ('Exito')
    case 'amarillo':
        print ('Advertencía')
    case _: 
        print ('ERROR')

