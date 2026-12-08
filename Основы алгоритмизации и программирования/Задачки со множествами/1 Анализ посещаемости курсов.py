group_1 = {'Иван', 'Мария', 'Петр', 'Сергей', 'Анна'}
group_2 = {'Мария', 'Анна', 'Дмитрий', 'Елена', 'Сергей'}

print(f"В обеих группах: {group_1.intersection(group_2)}")
print(f"Только в первой: {group_1.difference(group_2)}")
print(f"Только во второй: {group_2.difference(group_1)}")
print(f"Хотя бы в одной: {group_1.union(group_2)}")
print(f"Только в одной: {group_1.symmetric_difference(group_2)}")