#INT, FLOAT, STRING, NONE
#nombrando variables 
# camelCase = nombreAlumno,
# PascalCase = NombreAlumno,
# snake_case = nombre_alumno

# a = 433.32
# b = 0.2121
# print ('completed in %d %.2f' %(a,b))
# d = int, f = float, s = string

x = 5.33
y = 987.654
z = 84542.54232
print ('Numeros %d %d %d' %(x, y, z))
print(f'Numeros {z} {y} {x:.1f}')

#definir el mismo valor a dos variables
a = 50 
b = 50 

a = a + 1
# decir que son iguales pero no se actualiza los daos 
a==b

# si cambio a o b el otro numero se actualiza para que cumpla el IS
print(a is b)

print (id(a))
print (id(b))

x = 'NONE' 
if x : 
    print('No es NONE ')
else:
    print('Es NONE')

X =  True

if X : 
    print('X is true ')
else:
    print('X is False')

# convertir 0 en booleano (Falso)
print(bool(0))
# convertir 1 en booleano (True)
print(bool(1))