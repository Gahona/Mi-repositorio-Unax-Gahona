temperatura = []
altas = []
bajas = []

with open("maquinas.txt", "r") as f:
    for line in f:
        parte = line.split("!")
        print(line)

        for t in parte:
            if "TEMP=" in t:
                temp = int(t.replace("TEMP=", ""))
                temperatura.append(temp)

temperatura.sort(reverse=True)
print(temperatura)
length = int(len(temperatura))

for i in range(5):
    altas.append(temperatura[i])

temperatura.sort()

for i in range(5):
    bajas.append(temperatura[i])

with open("resultado.txt", "w") as f:
    f.write("=== INFORME DE TEMPERATURAS HELIOS FACTORY ===\n")
    f.write("\n")
    f.write("Top 5 maquinas por temperatura mas alta:\n")
    f.write("\n")
    
    contador = 1
    for t in altas:
        f.write(str(contador) + ". Temp: " + str(t) + "\n")
        contador = contador + 1
    
    f.write("\n")
    f.write("Top 5 maquinas por temperatura mas baja:\n")
    f.write("\n")
    
    contador1 = 1
    for t in bajas:
        f.write(str(contador1) + ". Temp: " + str(t) + "\n")
        contador1 = contador1 + 1

print("El Resultado.txt se ha creado correctamente")