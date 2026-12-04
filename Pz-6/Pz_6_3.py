# Дан список A размера N и целое число K (1 < K < 4, K < N ). Осуществить
# циклический сдвиг элементов списка влево на K позиций (при этом AN перейдет в
# AN_K, AN-1 — в AN-K-1, ..., A1 — в AN-K+1). Допускается использовать вспомогательный
# список из 4 элементов.
try:
    n = int(input("Введите размер списка N (N > 2): "))
    k = int(input("Введите сдвиг K (1 < K < 4 и K < N): "))

    if not (1 < k < 4):
        raise ValueError("число K должно быть строго больше 1 и меньше 4 (то есть 2 или 3).")

    if k >= n:
        raise ValueError("число K должно быть меньше размера списка N.")

    raw_input = input(f"Введите {n} элементов списка через пробел: ")
    A = [int(x) for x in raw_input.split()]

    if len(A) != n:
        raise ValueError(f"нужно ввести ровно {n} чисел, а введено {len(A)}.")

except ValueError as e:
    print(f"Ошибка ввода данных: {e}")

else:
    temp = [0] * 4
    for i in range(k):
        temp[i] = A[i]

    for i in range(n - k):
        A[i] = A[i + k]

    for i in range(k):
        A[n - k + i] = temp[i]

    print(f"Список после циклического сдвига влево на {k}: {A}")
