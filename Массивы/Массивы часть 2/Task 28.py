# Дан список целых чисел. Введите число и выведите индексы всех его вхождений.
# Индексы начинаются с нуля. Если числа нет в списке, выведите пустой список.

numbers = [5, 3, 5, 2, 5]
target = int(input("Введите число: "))
indices = []

for i in range(len(numbers)):
    if numbers[i] == target:
        indices.append(i)

print("Индексы:", indices)
