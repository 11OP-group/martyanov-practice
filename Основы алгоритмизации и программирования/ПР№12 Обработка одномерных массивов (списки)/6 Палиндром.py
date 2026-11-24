word = input("Введите слово: ")
word = list(word)

if word == word[::-1]:
    print("Это слово палиндром!")
else:
    print("Слово и слово, чё бубнить то?")