#Задание 15.1
import matplotlib.pyplot as plt

x = []
y = []

for i in range(1, 6):
    x.append(i)
    y.append(i ** 3)

fig, ax = plt.subplots()
ax.scatter(x, y)
ax.set_title('Первые 5 кубов')
ax.set_xlabel('Число')
ax.set_ylabel('Куб числа')
plt.show()

x = []
y = []

for i in range(1, 5001):
    x.append(i)
    y.append(i ** 3)

fig, ax = plt.subplots()
ax.scatter(x, y, s=5)
ax.set_title('Первые 5000 кубов')
ax.set_xlabel('Число')
ax.set_ylabel('Куб числа')
plt.show()


#Задание 15.2
import matplotlib.pyplot as plt

x = []
y = []

for i in range(1, 5001):
    x.append(i)
    y.append(i ** 3)

fig, ax = plt.subplots()
ax.scatter(x, y, c=y, cmap=plt.cm.Blues, s=5)
ax.set_title('Цветные кубы')
ax.set_xlabel('Число')
ax.set_ylabel('Куб числа')
plt.show()


#Задание 15.3
from random import choice

class RandomWalk():
    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        while len(self.x_values) < self.num_points:
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance

            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance

            if x_step == 0 and y_step == 0:
                continue

            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)