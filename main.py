import random

x = random.randint(0, 100)
print('Сыграй со мной в угадайку!\nЯ загадал число от 0 до 100')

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