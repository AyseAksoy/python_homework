print('''****************************
MENU                 PRICE 
1)TOAST              100 TL
2)RICE               150 TL
3)COLA                60 TL
4)WATER               20 TL
5)Close the program 
****************************''')

total = 0

while True:
    choice = input('Which product are you choosing? Please enter the number. ')
    if not choice.isdigit() or int(choice) not in  range(1,6):
        print('please enter a valid number. ')
        continue
    choice = int(choice)
                                                                        
    if choice == 1:
        while True:                                             # We used `while true` because I want the selection process to continue until a valid number is entered. 
            amount_t=input('How many toast do you want? ')
            if amount_t.isdigit() and int(amount_t) > 0:        # Here, we perform a comparison using int(amount_t).
                amount_t = int(amount_t)                        # We convert it to an integer so that we can add the total amount as a number.
                break
            print('Enter a valid number: ')
        total += 100 * amount_t

    elif choice == 2:
        while True:
            amount_r=input('How many rice do you want? ')
            if amount_r.isdigit() and int(amount_r) > 0:   
                amount_r = int(amount_r)
                break
            print('Enter a valid number: ')
        total += 150 * amount_r 

    elif choice == 3:
        while True:
            amount_c=input('How many cola do you want? ')
            if amount_c.isdigit() and int(amount_c) > 0:
                amount_c = int(amount_c)
                break
            print('Enter a valid number: ')
        total += 60 * amount_c
    
    elif choice == 4:
        while True:
            amount_w=input('How many water bottle do you want? ')
            if amount_w.isdigit() and int(amount_w) > 0:
                amount_w = int(amount_w)
                break
            print('Enter a valid number: ')
        total += 20 * amount_w

    else:
        print('The program is closing...')
        print('Your total payment is {} TL.'.format(total))
        break
    


