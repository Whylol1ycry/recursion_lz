def convert_to_base(number, base):
    cifry = "0123456789ABCDEF"#все цифры и буквы до 16
    if number < 0:#если число отрицательное
        return "-" + convert_to_base(-number, base)#ставим минус и переводим как положительное
    if number < base:#если число меньше основания
        return cifry[number]#возвращаем одну цифру
    return convert_to_base(number // base, base) + cifry[number % base]#находим частное и остаток, частное потом пройдет опять цикл и перейдёт в первом условии в нужное

num = int(input("Введите число: "))#вводим число
base = int(input("Введите основание (от 2 до 16): "))#вводим систему счисления

if 2 <= base <= 16:#проверяем что данные правильные
    answer = convert_to_base(num, base)#вызываем функцию
    print(answer)#выводим результат
else:#если ввели что-то не то
    print("Ошибка, Основание должно быть от 2 до 16.")#сообщаем об ошибке
