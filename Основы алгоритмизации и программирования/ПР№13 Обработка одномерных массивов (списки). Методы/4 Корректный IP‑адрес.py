set_of_nums_list = list(map(int, input("Введите IP адрес: ").split(".")))

if (0 <= set_of_nums_list[0] <= 255
        and 0 <= set_of_nums_list[1] <= 255
        and 0 <= set_of_nums_list[2] <= 255
        and 0 <= set_of_nums_list[3] <= 255):
    print("YES")
else:
    print("NO")