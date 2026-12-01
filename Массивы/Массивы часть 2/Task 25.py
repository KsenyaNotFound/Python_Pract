# Дан список целых чисел. Замените каждое отрицательное число нулём.

numbers = [-4, 3, 0, -7, 2]

for i in range(len(numbers)):
    if numbers[i] < 0:
        numbers[i] = 0

print(numbers)
