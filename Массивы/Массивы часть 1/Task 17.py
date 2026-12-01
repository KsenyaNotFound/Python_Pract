# В одномерном массиве из 100 чисел M[] подсчитайте количество элементов, удовлетворяющих условию 0 < M[i] <125.

from random import randint

numbers = []
count = 0
for i in range(100):
    number = randint(-50, 150)
    numbers.append(number)
    if 0 < number < 125:
        count += 1

print("Массив:", numbers)
print("Количество подходящих элементов:", count)
