# Дан список размера N. Найти номера двух ближайших элементов из этого списка (то
# есть элементов с наименьшим модулем разности) и вывести эти номера в порядке
# возрастания.
try:
    n = int(input("Введите размер списка N (N >= 2): "))
    if n < 2:
        raise ValueError(
            "размер списка должен быть не меньше 2, чтобы сравнить пару элементов."
        )

    raw_input = input(f"Введите {n} чисел через пробел: ")
    A = [float(x) for x in raw_input.split()]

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
