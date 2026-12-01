# Задано пять произвольных целых чисел (элементы массива).
# Определить, является ли их расположение в массиве упорядоченным (т.е. по возрастанию или по убыванию) или неупорядоченным.

numbers = []
for i in range(5):
    numbers.append(int(input(f"Введите число {i + 1}: ")))

ascending = sorted(numbers)
if numbers == ascending or numbers == ascending[::-1]:
    print("Массив упорядочен")
else:
    print("Массив не упорядочен")
