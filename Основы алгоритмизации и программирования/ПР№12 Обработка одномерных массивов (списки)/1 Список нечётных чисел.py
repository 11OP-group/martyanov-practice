n = int(input("Введите длину списка (от 1): "))
if n < 1:
    print("Вы ввели слишком мало!")

odd_numbers = list()
for i in range(1, n+1):
    if i % 2 != 0:
        odd_numbers.append(i)

print(f"Список нечётных чисел от 1 до {n}:\n{odd_numbers}")