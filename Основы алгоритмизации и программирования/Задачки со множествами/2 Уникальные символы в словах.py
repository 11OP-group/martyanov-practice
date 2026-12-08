word_1 = set(input("Первое слово: "))
word_2 = set(input("Второе слово: "))

print(f"Общие: {sorted(word_1.intersection(word_2))}")
print(f"Только в первом: {sorted(word_1.difference(word_2), reverse = True)}")
print(f"Только в втором: {sorted(word_2.difference(word_1), reverse = True)}")