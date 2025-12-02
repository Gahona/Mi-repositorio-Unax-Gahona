a = input("Introduce un numero ")
b = input("Introduce el segundo numero ")
c = input("Introduce el tercer numero ")
big = a

if b > big:
    big = b

if  c > big:
    big = c
print(f"El numero mas grande es{big}")