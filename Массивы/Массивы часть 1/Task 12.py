# Задан массив действительных чисел из N элементов (используйте генератор случайных чисел).
# Определить количество элементов, значения которых находятся в диапазоне от -100 до +100.

from random import uniform

size = int(input("Введите количество элементов: "))
numbers = []
count = 0

for i in range(size):
    number = round(uniform(-200, 200), 2)
    numbers.append(number)
    if -100 <= number <= 100:
        count += 1

print("Массив:", numbers)
print("Количество элементов в диапазоне от -100 до 100:", count)
