def ticket_price(miles):
    if miles >= 30:
        return 12
    elif miles >= 20:
        return 10
    elif miles >= 10:
        return 8
    else:
        return 5


def main():
    total_tickets = 0
    again = input('Enter a train passenger? (Yes or No): ').strip().lower()
    while again == 'yes':
        last_name = input('Last name: ')
        miles = float(input('Miles from downtown Chicago: '))
        price = ticket_price(miles)
        total_tickets += price
        print(f'{last_name} - Ticket price: ${price:.2f}')
        again = input('Enter another passenger? (Yes or No): ').strip().lower()
    print(f'Total of all tickets: ${total_tickets:.2f}')


if __name__ == '__main__':
    main()
