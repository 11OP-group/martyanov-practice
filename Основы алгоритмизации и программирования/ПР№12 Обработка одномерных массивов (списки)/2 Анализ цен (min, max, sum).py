PRICES = [1500, 500, 2000, 3500, 1000, 4500]

print("Эта программа выводит статистику заданных цен\n")

print(f"Самая высокая цена: {max(PRICES)}")
print(f"Самая низкая цена: {min(PRICES)}")
print(f"Общая стоимость товаров: {sum(PRICES)}")
print(f"Средняя цена: {sum(PRICES) / len(PRICES):.2f}")