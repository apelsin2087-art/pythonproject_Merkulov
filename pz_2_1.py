#Дано трёхзначное число. Вывести число полученное при прочтении исходного числа справа налево

number = int(input("ВВедите трёхзначное число:"))

units = number% 10
tens = (number // 10) % 10
hundreds = number // 100

reversed_number = units * 100 + tens * 10 + hundreds
if 100 <= number <= 999:
    units = number % 10
    tens = (number // 10) % 10
    hundreds = number // 100

    reversed_number = units * 100 + tens * 10 + hundreds
    print("Число справа налево:", reversed_number)
else:
    print("Ошибка! Введённое число не трёхзначное.")

