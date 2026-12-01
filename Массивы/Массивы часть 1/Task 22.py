# Создать массив на 10 целых чисел и заполнить его случайными значениями в диапазоне от 0 до 100.
# Найти минимальное и максимальное значения в массиве и вывести их на консоль.

from random import randint

numbers = []
for i in range(10):
    numbers.append(randint(0, 100))

print("Массив:", numbers)
print("Минимум:", min(numbers))
print("Максимум:", max(numbers))
