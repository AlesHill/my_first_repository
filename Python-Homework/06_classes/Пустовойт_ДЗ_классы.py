#Задание 1
class Book():
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_age(self):
        return 2026 - self.year


book1 = Book('Война и мир', 'Лев Толстой', 1869)
book2 = Book('1984', 'Джордж Оруэлл', 1949)
book3 = Book('Мастер и Маргарита', 'Михаил Булгаков', 1967)

print(f'Книга: {book1.title}, Автор: {book1.author}, Год: {book1.year}, Возраст: {book1.get_age()} лет')
print(f'Книга: {book2.title}, Автор: {book2.author}, Год: {book2.year}, Возраст: {book2.get_age()} лет')
print(f'Книга: {book3.title}, Автор: {book3.author}, Год: {book3.year}, Возраст: {book3.get_age()} лет')

#Задание 2
class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'Название ресторана: {self.restaurant_name}')
        print(f'Тип кухни: {self.cuisine_type}')

    def open_restaurant(self):
        print(f'Ресторан {self.restaurant_name} открыт!')


restaurant1 = Restaurant('Сакура', 'Японская')
restaurant2 = Restaurant('Белла Италия', 'Итальянская')
restaurant3 = Restaurant('Борщь', 'Россия')

restaurant1.describe_restaurant()
restaurant1.open_restaurant()

restaurant2.describe_restaurant()
restaurant2.open_restaurant()

restaurant3.describe_restaurant()
restaurant3.open_restaurant()

#Задание 3
class Shape():
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


rectangle1 = Rectangle(5, 10)
rectangle2 = Rectangle(4, 7)

circle1 = Circle(3)
circle2 = Circle(6)

print(f'Площадь первого прямоугольника: {rectangle1.area()}')
print(f'Площадь второго прямоугольника: {rectangle2.area()}')
print(f'Площадь первого круга: {circle1.area()}')
print(f'Площадь второго круга: {circle2.area()}')