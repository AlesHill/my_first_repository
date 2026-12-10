#Задание 1
sports = ['Футбол', 'Хоккей']

sport = input('Введите любимый вид спорта: ').strip()

sports.append(sport)
sports.sort()

print(sports)
#Задание 2
cities = (
    ('Москва', 13000000, 2561),
    ('Санкт-Петербург', 5600000, 1439),
    ('Казань', 1300000, 589)
)

print(f'Город: {cities[0][0]}, Население: {cities[0][1]} чел., Площадь: {cities[0][2]} км2.\nГород: {cities[1][0]}, Население: {cities[1][1]} чел., Площадь: {cities[1][2]} км2.\nГород: {cities[2][0]}, Население: {cities[2][1]} чел., Площадь: {cities[2][2]} км2.')
#Задание 3
food = {}

for i in range(1, 5):
    food[i] = input('Введите любимое блюдо: ').split()

print('Ваши любимые блюда:')

for i in food:
    print(i, food[i])

number = int(input('Какой номер блюда удалить?: '))

if number in food:
    del food[number]
else:
    print('Такого номера нет')

print('Оставшиеся блюда:')
names = list(food.values())
names.sort()
for name in names:
    print(name)