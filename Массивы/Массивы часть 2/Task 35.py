# Дан список из нескольких чисел. Найдите наибольшую сумму двух соседних элементов.

numbers = [-8, -3, -2, -6, -1]
largest_sum = numbers[0] + numbers[1]

for i in range(1, len(numbers) - 1):
    pair_sum = numbers[i] + numbers[i + 1]
    if pair_sum > largest_sum:
        largest_sum = pair_sum

print("Наибольшая сумма соседних элементов:", largest_sum)
