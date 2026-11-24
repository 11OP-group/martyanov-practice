import random

common_list = [random.randint(1, 10) for i in range(5)]
print(*common_list)

min_index = common_list.index(min(common_list))
common_list[0], common_list[min_index] = common_list[min_index], common_list[0]
print(*common_list)