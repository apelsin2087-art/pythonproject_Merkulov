# Дан список размера N. Найти номера двух ближайших элементов из этого списка (то
# есть элементов с наименьшим модулем разности) и вывести эти номера в порядке
# возрастания.
import random

try:
    # Генерируем случайный размер списка N (например, от 2 до 10)
    n = random.randint(2, 10)
    print(f"Сгенерированный размер списка N: {n}")

    if n < 2:
        raise ValueError(
            "размер списка должен быть не меньше 2, чтобы сравнить пару элементов."
        )

    # Генерируем список из n случайных чисел (округлим до 2 знаков для читаемости)
    A = [round(random.uniform(-50, 50), 2) for _ in range(n)]
    print(f"Сгенерированный список: {A}")

    if len(A) != n:
        raise ValueError(f"нужно ввести ровно {n} чисел, а введено {len(A)}.")

except ValueError as e:
    print(f"Ошибка ввода данных: {e}")

else:
    min_diff = abs(A[1] - A[0])
    idx1, idx2 = 0, 1

    for i in range(n - 1):
        for j in range(i + 1, n):
            diff = abs(A[j] - A[i])
            if diff < min_diff:
                min_diff = diff
                idx1, idx2 = i, j

    print(f"Номера ближайших элементов (считая с 1): {idx1 + 1} и {idx2 + 1}")
    print(f"Индексы в Python (считая с 0): {idx1} и {idx2}")
