print('Введите ваш возраст'); age = input()
if age.lstrip('-').isdigit():
        if int(age)>=0:
            if int(age) > 18:
                print('Вы совершеннолетний')
            else: print('Вы несовершеннолетний')
        else: print('Ошибка: возраст не может быть отрицательным!')
else: print('Ошибка: введено не число!')