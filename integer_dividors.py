def finding_integer_dividors(number):
    integer_dividors = []

    for i in range (1,number +1):
        if (number % i == 0):
            integer_dividors.append(i)
    return integer_dividors

print('Press enter to exit the program.')

while True:
    number = input('Enter a positive number:')
    if number == '':
            print('The program is closing...')
            break
    if not number.isdigit():
        print('Invalid input, please enter a positive number.')
        continue
    else:
        number = int(number)
        print('İnteger dividors:',finding_integer_dividors(number))


