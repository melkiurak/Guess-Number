import random

randomNumber = random.randint(1, 10)

guess = 0
attemps = 1

while guess != randomNumber:
    guess = int(input('Enter the number:'))
    if guess == randomNumber:
        print(f"Вы угадали число, а ваши попытки состовило {attemps}", )
    else:
        attemps += 1
        print('Вы неугадали число')

    
