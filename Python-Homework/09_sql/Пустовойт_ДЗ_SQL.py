#Задание 1
import sqlite3

with sqlite3.connect('books.db') as db:
    cursor = db.cursor()
    cursor.execute('PRAGMA foreign_keys = ON')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Authors(
        id INTEGER PRIMARY KEY,
        First_Name TEXT,
        Last_Name TEXT,
        Birth_Year INTEGER,
        Death_Year INTEGER,
        Bio TEXT);''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Books(
        id INTEGER PRIMARY KEY,
        Title TEXT,
        Published_Date INTEGER,
        Author_id INTEGER,
        FOREIGN KEY (Author_id) REFERENCES Authors(id));''')

    cursor.execute('INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?)', (1, 'Лев', 'Толстой', 1828, 1910, 'Русский писатель'))
    cursor.execute('INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?)', (2, 'Фёдор', 'Достоевский', 1821, 1881, 'Русский писатель'))
    cursor.execute('INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?)', (3, 'Александр', 'Пушкин', 1799, 1837, 'Русский поэт и писатель'))
    cursor.execute('INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?)', (4, 'Николай', 'Гоголь', 1809, 1852, 'Русский писатель'))
    cursor.execute('INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?)', (5, 'Антон', 'Чехов', 1860, 1904, 'Русский писатель'))

    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (1, 'Война и мир', 1869, 1))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (2, 'Анна Каренина', 1878, 1))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (3, 'Преступление и наказание', 1866, 2))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (4, 'Идиот', 1869, 2))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (5, 'Евгений Онегин', 1833, 3))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (6, 'Капитанская дочка', 1836, 3))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (7, 'Мёртвые души', 1842, 4))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (8, 'Ревизор', 1836, 4))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (9, 'Вишнёвый сад', 1904, 5))
    cursor.execute('INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?)', (10, 'Чайка', 1896, 5))
    db.commit()

    #Задание 2
    def show_authors():
        cursor.execute('SELECT * FROM Authors')
        for author in cursor:
            print(author)

    def show_books():
        cursor.execute('SELECT * FROM Books')
        for book in cursor:
            print(book)

    #Задание 3
    def add_author():
        number = int(input('Введите ID автора: '))
        name = input('Введите имя автора: ')
        surname = input('Введите фамилию автора: ')
        birth = int(input('Введите год рождения: '))
        death = input('Введите год смерти (можно оставить пустым): ')
        bio = input('Введите биографию: ')

        if death == '':
            death = None
        else:
            death = int(death)

        cursor.execute('INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?)', (number, name, surname, birth, death, bio))
        db.commit()
        print('Автор добавлен')

    def add_book():
        number = int(input('Введите ID книги: '))
        title = input('Введите название книги: ')
        year = int(input('Введите год публикации: '))
        author = int(input('Введите ID автора: '))

        cursor.execute('INSERT INTO Books VALUES (?, ?, ?, ?)', (number, title, year, author))
        db.commit()
        print('Книга добавлена')

    #Задание 4
    print('Меню программы:\n1) Отобразить данные об авторах\n2) Отобразить данные о книгах\n3) Добавить нового автора\n4) Добавить новую книгу')

    choice = input('Введите соответствующее число (1-4): ')

    if choice == '1':
        show_authors()
    elif choice == '2':
        show_books()
    elif choice == '3':
        add_author()
    elif choice == '4':
        add_book()
    else:
        print('Введено неверное значение')

db.close()
