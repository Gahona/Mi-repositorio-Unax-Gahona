#Importar el system 
import sys


# print(sys.version )
#print(sys.version_info) 

# Mis primeros comntarios en Python
'''
este comentario es de
 varias lineas
'''
#  help(sys) sirve para obtener ayuda sobre el modulo sys
#   help(sys.version_info) sirve para obtener ayuda sobre el atributo version_info 
#print(dir(sys))  #  muestra todos los atributos y metodos 

'''
Actividad platform:
usando el modulo platform, crear un programa para mostrar informaion del plataform
'''
import platform
print(platform.platform())
print(platform.processor())