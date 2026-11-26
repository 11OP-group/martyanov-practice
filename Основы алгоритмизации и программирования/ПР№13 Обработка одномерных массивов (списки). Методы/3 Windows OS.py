f_path = input("Введите полный пусть к файлу: ")

f_path = f_path.split("\\")
print(f"Файл на диске {f_path[0]}")
for i in range(1, len(f_path)-1):
    print(f_path[i])

print(f_path[-1] + "   <-")