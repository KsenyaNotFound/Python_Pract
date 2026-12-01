# Создайте новый список без повторов, сохранив порядок первых вхождений.

numbers = [3, 1, 3, 2, 1, 4]
unique = []

for number in numbers:
    if number not in unique:
        unique.append(number)

print(unique)
