# Дана матрица из двух строк. Поменяйте строки местами и выведите матрицу.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
matrix[0], matrix[1] = matrix[1], matrix[0]

for row in matrix:
    print(row)
