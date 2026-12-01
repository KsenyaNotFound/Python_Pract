# Задан генератором случайных чисел одномерный массив из действительных чисел. Найдите максимальное и минимальное число этого массива.

from random import uniform

numbers = []
for i in range(10):
    numbers.append(round(uniform(-100, 100), 2))

print("Массив:", numbers)
print("Минимум:", min(numbers))
print("Максимум:", max(numbers))
