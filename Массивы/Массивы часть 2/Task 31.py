# Дан список из нескольких чисел. Перенесите первый элемент в конец.

numbers = [10, 20, 30, 40]
first = numbers.pop(0)
numbers.append(first)

print(numbers)
