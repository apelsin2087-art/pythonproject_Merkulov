#Дано целое положительное число. Проверить истинность высказывания: "Данное число является четным двузначным"
while True:
    try:
        number = int(input("Введите целое положительное число: "))

        if number > 0:
            break
        else:
            print("Ошибка: число должно быть больше нуля!")

    except ValueError:
        print("Ошибка: введено не целое число. Попробуйте еще раз.")

is_even = (number % 2 == 0)
is_two_digit = (10 <= number <= 99)

result = is_even and is_two_digit

print(f"Результат проверки: {result}")