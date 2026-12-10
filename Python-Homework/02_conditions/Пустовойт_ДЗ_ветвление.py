#1
num_1 = int(input('Введите первое число: '))
num_2 = int(input('Введите второе число: '))
if num_1 > num_2:
    print(f'Вы ввели: {num_2}, {num_1}')
elif num_2 < num_1:
    print(f'Вы ввели: {num_1}, {num_2}')

#2
color = input('Введи свой любимый цвет на английзком: ').strip()
if color == 'RED' or color == 'Red' or color == 'red':
    print('«I like red too»')
else:
    print(f'«I don’t like {color}, I prefer red»')