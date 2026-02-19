while True:
    print('Введите число:'); num = input()
    if num == 'exit':
        print('Выход из программы...')
        break
    if num.lstrip('-').isdigit():
            print(f'В этом числе {len(num)} цифры')
    else: print('Ошибка: данные не являются числом.')