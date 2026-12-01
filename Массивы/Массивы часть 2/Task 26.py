# Дан список чисел. Поменяйте местами первый и последний элементы.

numbers = [2, 4, 6, 8, 10]
numbers[0], numbers[-1] = numbers[-1], numbers[0]
print(numbers)
