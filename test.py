n = int(input("Введите число меньше 30: "))

if n < 30:
    for i in range(1, n + 1):
        print(i)
else:
    print("Число должно быть меньше 30")
