# Дана строка. Преобразовать в ней все строчные буквы (как латинские, так и русские)
# в прописные.

try:
    text = input("Введите строку: ")

    if not text.strip():
        raise ValueError("строка не должна быть пустой.")

except ValueError as e:
    print(f"Ошибка ввода данных: {e}")
except Exception as e:
    print(f"Непредвиденная ошибка: {e}")

else:

    result = text.upper()
    print(f"Результат: {result}")
