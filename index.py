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
    case 2:
        maximum = 20
    case 3:
        maximum = 50
    case 4:
        maximum = 100
print('you chose:', maximum)
num = random.randint(1, maximum)
score = maximum
