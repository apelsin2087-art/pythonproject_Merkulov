# Дан список A ненулевых целых чисел размера 10. Вывести значение первого из тех
# его элементов AK, которые удовлетворяют неравенству AK < A10. Если таких
# элементов нет, то вывести 0.

import random

try:
    # Генерируем 10 случайных ненулевых целых чисел (от -50 до 50, исключая 0)
    A = [random.choice([x for x in range(-50, 51) if x != 0]) for _ in range(10)]
    print(f"Сгенерированный список: {A}")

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

