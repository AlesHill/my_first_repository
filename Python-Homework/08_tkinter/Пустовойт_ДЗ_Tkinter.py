#Задание 1
from tkinter import *

clicks = 0

def click():
    global clicks
    clicks += 1
    result.config(text=f'Количество нажатий: {clicks}')


window = Tk()
window.title('Счётчик кликов')
window.geometry('300x150')

result = Label(window, text='Количество нажатий: 0')
result.pack()

button = Button(window, text='Нажми на меня', command=click)
button.pack()

window.mainloop()

#Задание 2
from tkinter import *

def convert():
    celsius = float(temp.get())
    fahrenheit = celsius * 9 / 5 + 32

    result.config(text=f'Температура: {fahrenheit} °F')


window = Tk()
window.title('Конвертер температур')
window.geometry('350x200')

label = Label(window, text='Введите температуру в градусах Цельсия:')
label.pack()

temp = Entry(window)
temp.pack()

button = Button(window, text='Конвертировать', command=convert)
button.pack()

result = Label(window, text='')
result.pack()

window.mainloop()