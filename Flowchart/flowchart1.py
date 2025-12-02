sum_nums = 0
count = 0

while True:
    num = input("Dime un numero ")
    
    if num.isnumeric():
        sum_nums = sum_nums + int(num)
        count += 1
    else:
        break

media = sum_nums / count
print(f"La suma total es {sum_nums} y la media total es {media}")