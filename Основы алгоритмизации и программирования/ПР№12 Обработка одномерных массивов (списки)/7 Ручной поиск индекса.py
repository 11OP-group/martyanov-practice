numbers = [10, 20, 30, 40, 50]

number = int(input("Введите интересующее число: "))

found = False
for i in range(0, len(numbers)):
    if numbers[i] == number:
        print(f"Индекс искомого элемента: {i}")
        found = True
        break

if not found:
    print("Такого числа нет в списке")