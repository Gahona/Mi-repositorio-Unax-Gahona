# Tarea 1:
# Preguntar al usuario, las veces que sean necesarias, para la contraseña correcta, que es 'password'.
# En cuanto lo introduzca correctamente, imprimir un mensaje Acceso 'concedido'.
clave = ""
while clave != "Password":
    clave = input("Introducir la contraseña ")
    if clave != "Password": print("Acesso denegado")
print("Acesso concedido")