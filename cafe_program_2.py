def show_menu():
    print('''****************************
    --- FOODS ---              PRICE
    1)  TOAST                 100 TL
    2)  RICE                  150 TL
    3)  HAMBURGER             220 TL
    4)  CHICKEN WRAP          180 TL
    5)  PASTA                 170 TL
    6)  FRENCH FRIES           90 TL

    --- DESSERTS ---
    7)  CHEESECAKE            140 TL
    8)  CHOCOLATE CAKE        130 TL
    9)  BROWNIE               110 TL
    10) ICE CREAM              80 TL
    11) BAKLAVA               160 TL

    --- DRINKS ---
    12) COLA                   60 TL
    13) WATER                  20 TL
    14) TEA                    25 TL
    15) COFFEE                 70 TL

    16) Close the program
    17) Remove a product from the order
    ****************************''')

total = 0
menu = {
    1: ('TOAST',100),
    2: ('RICE',150),
    3: ('HAMBURGER',220),
    4: ('CHICKEN WRAP',180),
    5: ('PASTA',170),
    6: ('FRENCH FRIES',90),
    7: ('CHEESECAKE',140),
    8: ('CHOCOLATE CAKE',130),
    9: ('BROWNIE',110),
    10: ('ICE CREAM',80),
    11: ('BAKLAVA',160),
    12: ('COLA',60),
    13: ('WATER',20),
    14: ('TEA',25),
    15: ('COFFEE',70),
}

CLOSE_NUMBER = 16
REMOVE_NUMBER = 17

def select_product():                                           # Asks the user for a product number until a valid one is entered.
    while True:                                    
        choice = input('Which product are you choosing? Please enter the number. ')
        if choice.isdigit():                                    # isdigit() checks if the text contains only digits.
            choice = int(choice)
            if choice in menu or choice == CLOSE_NUMBER or choice == REMOVE_NUMBER:
                return choice
        print('Please enter a valid number.')                   # If we reach here, the input was wrong.

def ask_amount(product_name):
    while True:
        amount = input('How many {} do you want?'.format(product_name.lower()))
        if amount.isdigit() and int(amount) > 0:
            return int(amount)
        print('Please enter a valid number')

def update_total(total,price,amount):
    total = total + price * amount
    print('Subtotal: {} TL'.format(total))
    print()
    return total

def print_receipt(orders):
    print()
    print('************RECEIPT*************')
    for number, amount in orders.items():
        name, price = menu[number]          # Find name and price in the menu
        cost = price * amount                      # Cost of this line
        print('{} * {} = {} TL.'.format(name,amount,cost))

def remove_product(orders,total):
    if not orders:
        print('Your order is empty. There is nothing to remove.')
        print()
        return total
    print_receipt(orders)                         # Show the current order so the user can see what to remove

    while True:
        number = input('Which product do you want to remove? Please enter the number: ')
        if number.isdigit() and int(number) in orders:      # The number must be a product that is IN THE ORDER, not only in the menu
            number = int(number)
            break
        print('This product is not in your order.')

    name, price = menu[number]
    current_amount = orders[number]                        # How many are in the order now

    while True:
        amount = input('How many {} do you want to remove? (1-{}): '.format(name.lower(),current_amount))
        if amount.isdigit() and 1 <= int(amount) <= current_amount:
            amount = int(amount)
            break
        print('Please enter a valid number.')
    orders[number] = current_amount - amount         # If the amount becomes 0, delete the product from the dictionary

    if orders[number] == 0:
        del orders[number]
    total = total - price * amount
    print('{} *{} removed. Subtotal: {} TL.'.format(name,amount,total))
    print()
    return total

def confirm_order():
    while True:
        answer = input('Do you want to confirm your order? (y/n): ')
        answer =answer.strip().lower()                         # .strip() removes spaces, .lower() makes letters small: 'Y ' -> 'y'
        if answer == 'y':
            return True
        if answer == 'n':
            return False
        print('Please enter y or n.')

show_menu()                                       #Show the menu once at the start
orders = {}

while True:
    choice = select_product()
    if choice == CLOSE_NUMBER:
        break
    if choice == REMOVE_NUMBER:       # If the user chooses 17, remove a product and go back to the start of the loop
        total = remove_product(orders, total)
        continue  # Skip the lines below 
    name, price = menu[choice]                  # Get the name and price of the chosen product from the dictionary
    amount = ask_amount(name)                 
    orders[choice] = orders.get(choice,0) + amount     # Save the order. orders.get(choice, 0) gives the old amount, or 0 if this product was not ordered before. Then we add the new amount.
    total = update_total(total,price,amount)    # Save the returned value into total (do not forget "total =")

if orders:
    print_receipt(orders)
    print('TOTAL: {} TL'.format(total))

    if confirm_order():
        print('Your order is confirmed. Your total payment is {} TL.'.format(total))
    else:
        print('Your order is cancelled. You will not pay anything.')
else:
    print('You did not order anything.')

print('The program is closing...')

input('Press enter to exit...')




   
                                                                        
    
    


