intro = "Un Product Manager en un entorno ágil es responsable de definir la visión del producto, priorizar las tareas (backlog) y asegurar que el equipo entregue valor al cliente de forma continua. Colabora estrechamente con desarrollo, diseño y stakeholders para alinear objetivos y resultados."
problema = "La Product Manager, Maria, dice: 'Olvídense de las pruebas y la revisión de código, lancen el producto ya; los clientes lo necesitan.” “No importa si hay errores, los corregimos después.” “Cada día que esperamos, perdemos dinero.” “El cliente no notará los fallos.” “Lo importante es salir antes que la competencia.” “Prefiero pedir disculpas luego que retrasar el lanzamiento!'"
task = "Escribir un programa en Python que pregunta al usuario qué haría y luego mostrar las consecuencias de esa decisión."


print(intro)
print(problema)
print(task)


accionOpciones = """
¿Qué vas a hacer?
Escribe 's' para saltar las pruebas.
Escribe 'c' para no hacer la revision de código
Escribe 'p' para no avisar de los problemas 
Escribe 'e' para no tener seguridad
Escribe 'o' para errores en los pagos
"""


accion = input(accionOpciones)

if accion == 's' :

    print  ('Si te saltas las pruebas vas a tener muchos errores y bugs. Siempre hay que hacer pruebas antes de lanzar el programa.')

elif accion == 'c':

    print  ('Esta es una muy mala opcion ya que si no revisas el codigo puede que haya errores que afecten directamente a algun apartdo del programa el cual puede dificultar el uso o la interacion del usuario con el programa.')

elif accion == 'p':

    print  ('Si no se notifican los problemas los errores van a seguir estando y no vas a poder avisar al programador para poder solucionarlo.')

elif accion == 'e':

    print  ('Si el programa no tiene seguridad cualquiera podria acceder a los datos de los demás clientes.')

elif accion == 'o':

    print  ('Si el programa tiene errores en los pagos puede que las cantidades de los productos esten mal o que los datos bancarios de los usuarios esten vulnerables para los hackers.')

else :
    print  ('No has seleccionado ninguna opción')