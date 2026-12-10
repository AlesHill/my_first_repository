#Задание 1

name = input('Введите имя: ')
surname = input('Введите фамилию: ')
print(f'Hello {name} {surname}')

#Задание 2

days = int(input('Введите количество дней: '))

hour = days * 24
minut = hour * 60
second = minut * 60

print(f'Часов: {hour}\nМитинут: {minut}\nСекеунд: {second}')

#Задание 3

text = input('Введите строку стихотворения: ')
print(f'Длина строки: {len(text)}')

# Я знаю, что мы на паре не проходили циклы и ветвление, но защиту от дурака я всё равно написал
# P.S. Не добавляйте меня в сильный трек, пожалуйста

start = int(input('Введите начальную позицию: '))

while start < 0 or start > len(text)-1:
    print('Ошибка! Начальная позиция выходит за пределы строки.')
    start = int(input('Введите начальную позицию: '))

end = int(input('Введите конечную позицию: '))

while end < 0 or end > len(text)-1:
    print(f'Ошибка! Начальная позиция выходит за пределы строки.')
    end = int(input('Введите конечную позицию: '))

print(text[start-1:end])
