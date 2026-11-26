n = int(input("Введите число строк: "))
output_list = []
for i in range(n):
    line = input("Строка: ")
    line = list(line)
    output_list += line

print(f"Выходной список:\n{output_list}")