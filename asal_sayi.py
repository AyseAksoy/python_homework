def prime_number(number):
    if number < 2:
        return False
    for i in range(2,number):
        if number % i == 0:
            return False
    return True 

print('Press enter to exit.')


while True:
    number = input('Enter a positive number: ')
    if number == '':
        break 
    if not number.isdigit():
        print('Invalid input, please enter a positive number.')
        continue
    number = int(number)
    if prime_number(number):
        print(number, 'is a prime number.')
    else:
        print(number, 'is not a prime number.')
    


