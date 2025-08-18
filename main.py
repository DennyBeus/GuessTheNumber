import random

print('Сыграй со мной в угадайку!\nДавай зададим диапазон')
a = int(input('Введи наименьшее число: '))
b = int(input('Введи наибольшее число: '))
x = random.randint(a, b)
print(f'Я загадал число от {a} до {b} включительно')

while True:
    y = int(input('Введи число: '))
    if y > x:
        print('Слишком много, попробуй еще раз')
        continue
    elif y < x:
        print('Слишком мало, попробуй еще раз')
        continue
    else:
        print('Ты угадал, поздравляю!')
        break