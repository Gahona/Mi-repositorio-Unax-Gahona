"""
Pide al usuario que escriba su nombre y luego verifica si su nombre es “Ana”. Si es Ana, imprime un mensaje como 'Hola Ana, espero que pases un buen dia'; si no, imprime un mensaje genérico.

Modificar el programa: si el usuario introduce 'ana' con miníscula a, mostrar el mismo mensaje pero con 'Ana' con mayúscala A.
"""
nombre = input("Dime tu nombre ")
nombre = nombre.lower()
if nombre == "ana":
    print('Hola ana, espero que pases un buen dia')
else:
    print(f"Hola, {nombre}")
