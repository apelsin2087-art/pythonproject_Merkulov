# Дан список A ненулевых целых чисел размера 10. Вывести значение первого из тех
# его элементов AK, которые удовлетворяют неравенству AK < A10. Если таких
# элементов нет, то вывести 0.

try:
    raw_input = input("Введите 10 ненулевых целых чисел через пробел: ")
    A = [int(x) for x in raw_input.split()]

    if len(A) != 10:
        raise ValueError(f"нужно ввести ровно 10 чисел, а введено {len(A)}.")

    if 0 in A:
        raise ValueError("все числа в списке должны быть ненулевыми.")

except ValueError as e:
    print(f"Ошибка ввода данных: {e}")

else:
    result = 0
    for element in A[:-1]:
        if element < A[-1]:
            result = element
            break

    print(f"Результат: {result}")
