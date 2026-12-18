import random

def int_input(message):
    result = input(message)
    while not result.isdigit() or int(result)%1>0:
        print('input must be a whole number')
        result = input(message)
    return int(result)

def int_input_range(message, min_max):
    result = int_input(message)
    while min_max[0]>choose or choose>min_max[1]:
        print('input must be between {0}-{1}'.format(*min_max))
        result = input(message)
    return int(result)

def choice():
    choose = int_input_range('pick a maximum.\n\t[1] 10\n\t[2] 20\n\t[3] 50\n\t[4] 100\n', [1, 4])
match choose:
    case 1:
        maximum = 10
        score   = 15
    case 2:
        maximum = 20
        score   = 20
    case 3:
        maximum = 50
        score   = 25
    case 4:
        maximum = 100
        score   = 30
    print('you chose:', maximum)
    return [maximum, score]

def feedback(num, guess):
    global score, guessed_corectly
    diff = num - guess
    if diff == 0:
        guessed_corectly = True
    else:
        if abs(diff) < 3:
            print('you\'re a bit off.')
        elif abs(diff) > maximum*0.4:
            print('you\'re way off.')
        if diff < 0:
            print('you need to go lower.')
        else:
            print('you need to go higher.')
        score -= 1

play_again = True
while play_again:
    maximum, score = choice()
    num = random.randint(1, maximum)
    guessed_corectly = False
    while not guessed_corectly and score>0:
        print('Current Score:', score)
        message = f'pick a number between 1-{maximum}: '
        guess = int_input_range(message, [1, maximum])
        feedback(num, guess)
    if guessed_corectly:
        print('Correct, the number was', num)
        print('Score:', score)
        print('Try to beat that')
    else:
        print('Sorry, but the number was', num)
        print('Try Again')
    play_again = input('Play again? [y/N]:').lower() != 'y'
print('Thanks For Playing!!')
