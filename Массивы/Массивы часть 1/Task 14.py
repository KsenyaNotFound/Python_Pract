# Задан массив действительных чисел из N элементов (используйте генератор случайных чисел).
# Определить количество элементов, значения которых находятся вне диапазона от -10 до +10.

from random import uniform

size = int(input("Введите количество элементов: "))
numbers = []
count = 0

for i in range(size):
    number = round(uniform(-20, 20), 2)
    numbers.append(number)
    if number < -10 or number > 10:
        count += 1

print("Массив:", numbers)
print("Количество элементов вне диапазона от -10 до 10:", count)
