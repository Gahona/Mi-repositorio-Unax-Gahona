print('Bienvenido a el banco Santander')

usuarios = 'unax'
contraseña = 1234

inicioSesion = input('Dime tu usuario ')
if usuarios == inicioSesion:
    print (f'Bienvenido {usuarios} ')

    inicioSesion2 = int(input('Dime tu contraseña '))

    if contraseña == inicioSesion2:
        print (f'Bienvenido {usuarios}')
    else:
        print('La contraseña es incorrecta')
else:
    print('El usuario es incorrecto ')
