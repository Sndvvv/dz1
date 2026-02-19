print('Введите ваше число'); num = input()
if num.isdigit():
    if int(num) % 2 == 0:
        print('Число положительное')
    else: print('Число не положительное')
else: print('Неверный формат')