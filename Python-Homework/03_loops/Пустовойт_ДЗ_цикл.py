#Задание 1
number = int(input('Введите число от 1 до 12, для которого хотите увидеть таблицу умножения: '))
a=0
print(f'Таблица умножения для числа {number}:')
for i in range(0,11):
    print(f'{a} * {number} = {a*number}')
    a += 1
    
#Задание 2
answer = input('В каком направлении хотите вести отсчёт?(прямой/обратный): ').strip()
print(answer.lower())
if answer.lower() == 'прямой':
    num = int(input('Введите число: '))
    for i in range(1, num + 1):
        print(i)
elif answer.lower() == 'обратный':
    num = int(input('Введите чсило меньше 20: '))
    for i in range(20, num - 1, -1):
        print(i)
else:
    print('«I don\'t understand»')
#Задание 3
num = int(input('Введите случайное число: '))
while num > 5:
    num = int(input('Введите ещё одно случайное число: '))
print(f'«The last number you entered was a {num}»')