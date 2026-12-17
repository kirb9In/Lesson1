a = int(input("Введите число"))
dl = 0


for i in range(2, int(a**0.5)+1):
    if a % i == 0:
        dl += 2

if dl == 0:
    print("Простое")
else:
    print("Не простое")