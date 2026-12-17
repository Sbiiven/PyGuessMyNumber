import random

def intinput(message):
    result = input(message)
    while not result.isdigit() or int(result)%1>0:
        print('input must be a whole number')
        result = input(message)
    return int(result)

choose = intinput('pick a maximum.\n\t[1] 10\n\t[2] 20\n\t[3] 50\n\t[4] 100\n')
while 1>choose or choose>4:
    print('input must be between 1-4')
    choose = intinput('pick a maximum.\n\t[1] 10\n\t[2] 20\n\t[3] 50\n\t[4] 100\n')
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
num = random.randint(1, maximum)
guessed_corectly = False
while not guessed_corectly and score>0:
    print('Current Score:', score)
    message = f'pick a number between 1-{maximum}: '
    guess = intinput(message)
    while 1>guess or guess>maximum:
        print(f'input must be between 1-{maximum}')
        guess = intinput(message)
    diff = num - guess
    if diff == 0:
        guessed_corectly = True
        break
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
if guessed_corectly:
    print('Correct, the number was', num)
    print('Score:', score)
    print('Try to beat that')
else:
    print('Sorry, but the number was', num)
    print('Try Again')
