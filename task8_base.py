a = int(input("Введите число"))

fk = 1

for i in range(1, a+1):
    fk *= i
print(f"Факториал числа {a} = {fk}")

