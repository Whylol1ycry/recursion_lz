def add_large_numbers(num1, num2, perenos=0):
    if num1 == "" and num2 == "" and perenos == 0:#если обе строки кончились и переноса нет
        return ""#возвращаем пустую строку
    if num1 != "":
        cifra1 = int(num1[-1])
    else: cifra1 = 0#берём последнюю цифру первого числа или 0
    if num2 != "":
        cifra2 = int(num2[-1])
    else: cifra2 = 0#берём последнюю цифру второго числа или 0
    summa = cifra1 + cifra2 + perenos
    ostatok = summa % 10#находим цифру которую запишем в ответ
    new_perenos = summa // 10#находим сколько переносим в следующий разряд
    return add_large_numbers(num1[:-1], num2[:-1], new_perenos) + str(ostatok)#идем дальше влево и приклеиваем цифру

a = input("Введите первое большое число: ")#вводим первое число как строку
b = input("Введите второе большое число: ")#вводим второе число как строку
answer = add_large_numbers(a, b)#вызываем функцию сложения
print("Сумма чисел равна:", answer)#выводим понятный результат