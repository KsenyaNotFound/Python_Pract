# Задана квадратная матрица целых чисел. Подсчитайте количество отрицательных и положительных элементов,
# а также выведите на печать координаты нулевых элементов (номер строки и номер столбца).

matrix = [
    [1, 0, -2],
    [-3, 4, 0],
    [0, -5, 6],
]

positive = 0
negative = 0
zeros = []

for row, numbers in enumerate(matrix, start=1):
    for column, number in enumerate(numbers, start=1):
        if number > 0:
            positive += 1
        elif number < 0:
            negative += 1
        else:
            zeros.append((row, column))

print("Положительных элементов:", positive)
print("Отрицательных элементов:", negative)
print("Координаты нулей (строка, столбец):", zeros)
