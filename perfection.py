def sum_deliteley(n, delitel=1):
    if delitel >= n:#если делитель дошёл до самого числа
        return 0#заканчиваем проверку
    if n % delitel == 0:#если число делится без остатка
        return delitel + sum_deliteley(n, delitel + 1)#прибавляем этот делитель и проверяем следующий
    else: return sum_deliteley(n, delitel + 1)#если не делится, то просто проверяем следующий делитель
def is_perfect_number(n):
    if n <= 1:#числа меньше или равные 1 не бывают совершенными
        return False#возвращаем False
    return sum_deliteley(n) == n#сравниваем сумму делителей с самим числом

num = int(input("Введите целое число:"))#вводим число с клавиатуры
answer = is_perfect_number(num)#вызываем функцию проверки
if answer:#если вернулось True
    print(answer)#сообщаем что число совершенное
else:#если вернулось False
    print(answer)#сообщаем что нет