# Выведите элементы списка, которые больше его среднего значения.

numbers = [2, 4, 6, 8, 10]
average = sum(numbers) / len(numbers)

print("Элементы больше среднего:")
for number in numbers:
    if number > average:
        print(number)
