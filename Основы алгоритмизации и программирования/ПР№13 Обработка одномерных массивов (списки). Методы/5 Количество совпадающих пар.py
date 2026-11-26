set_of_nums_list = list(map(int, input("Введите числа: ").split(" ")))

pairs = 0

#Данный вложенный цикл показывает число пар х2
#Поскольку всегда проверяются 2 числа
#Если есть одна пара, то будет и вторая
for i in range(0, len(set_of_nums_list)):
    for j in range(0, len(set_of_nums_list)):
        if set_of_nums_list[i] == set_of_nums_list[j] and i != j:
            pairs += 1

print(f"Число пар: {pairs}")