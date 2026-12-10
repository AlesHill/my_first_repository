#Задание 1
file = open('Numbers.txt', 'w')
file.write('5,10,15,20,25')
file.close()

print('Файл Numbers.txt создан')

#Задание 2
file = open('Books.csv', 'w', encoding='utf-8')

file.write('Книги,Автор,Год выпуска\n')
file.write('Война и мир,Лев Толстой,1869\n')
file.write('1984,Джордж Оруэлл,1949\n')
file.write('Мастер и Маргарита,Михаил Булгаков,1967\n')
file.write('Преступление и наказание,Фёдор Достоевский,1866\n')
file.write('Евгений Онегин,Александр Пушкин,1833\n')

file.close()

print('Файл Books.csv создан')

#Задание 3
book = input('Введите название книги: ')
author = input('Введите автора книги: ')
year = input('Введите год выпуска: ')

file = open('Books.csv', 'a', encoding='utf-8')
file.write(f'{book},{author},{year}\n')
file.close()

file = open('Books.csv', 'r', encoding='utf-8')

for row in file:
    print(row.strip())

file.close()