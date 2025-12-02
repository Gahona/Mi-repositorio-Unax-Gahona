# Tarea 5:
# Queremos imprimir lo siguiente en la pantalla:
# *
# **
# ***
# ****
# *****
# ******

# Modificarlo para imprimir:
# *
# **
# ***
# ****
# *****
# ******
# *****
# ****
# ***
# **
# *
# """

punto = "*"

while punto < "*******":
    print(punto)
    punto = punto + "*"
while punto > "*":
    print(punto)
    punto = punto[:-1]
print(punto)
punto = punto[:-1]

    