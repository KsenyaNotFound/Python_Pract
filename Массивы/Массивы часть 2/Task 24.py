# Дан список целых чисел. Найдите сумму его чётных элементов.

numbers = [3, 8, -2, 5, 6]
total = 0

for number in numbers:
    if number % 2 == 0:
        total += number

print("Сумма чётных элементов:", total)
