import random

randomNumber = random.randint(1, 10)

guess = 0

while guess != randomNumber:
    guess = int(input('Enter the number:'))
    if guess == randomNumber:
        print('Вы угадали число')
    else:
        print('Вы неугадали число')
    
