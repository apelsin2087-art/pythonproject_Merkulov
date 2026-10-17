#дано трёхзначное число. вывести число, полученное при прочтении исходного числа справа налево

while True:
    try:
        num = int(input("Введите трёхзначное число: "))

        if 100 <= num <= 999:
            break
        else:
            print("Ошибка: Вы ввели число, которое не является трёхзначным!")

    except ValueError:
        print("Ошибка: Пожалуйста, введите корректное целое число!")
reversed_num = 0

while num > 0:
    last_digit = num % 10
    reversed_num = (reversed_num * 10) + last_digit
    num = num // 10


print("Число справа налево:", reversed_num)