# Введите с клавиатуры строку произвольной длины и подсчитайте процент вхождения гласных букв латинского алфавита в строку (не различая регистры).

text = input("Введите строку: ")
vowels = "aeiouy"
count = 0

for character in text:
    if character.lower() in vowels:
        count += 1

percentage = 0
if text:
    percentage = count / len(text) * 100

print(f"Процент латинских гласных: {percentage:.2f}%")
