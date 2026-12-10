def input_num():
    num = int(input('Введите число: ')).strip()
    return num


def countdown(num):
    for i in range(1, num + 1):
        print(i)


num = input_num()
countdown(num)
