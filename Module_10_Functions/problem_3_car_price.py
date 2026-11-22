def out_the_door_price(msrp, make, model, electric_code):
    make = make.strip().lower()
    model = model.strip().lower().replace(' ', '')
    electric_code = electric_code.strip().upper()
    if make == 'honda' and model == 'accord':
        discount_percent = 0.10
    elif make == 'toyota' and model == 'rav4':
        discount_percent = 0.15
    elif electric_code == 'Y':
        discount_percent = 0.30
    else:
        discount_percent = 0.05
    discounted_price = msrp * (1 - discount_percent)
    return discounted_price * 1.07


def main():
    total_msrp = 0
    total_sales_price = 0
    again = input('Enter a vehicle? (Yes or No): ').strip().lower()
    while again == 'yes':
        make = input('Make: ')
        model = input('Model: ')
        electric = input('Electric vehicle? (Y or N): ')
        msrp = float(input('MSRP: $'))
        price = out_the_door_price(msrp, make, model, electric)
        total_msrp += msrp
        total_sales_price += price
        print(f'{make} {model} - Out-the-door price: ${price:,.2f}')
        again = input('Enter another vehicle? (Yes or No): ').strip().lower()
    print(f'Total MSRP: ${total_msrp:,.2f}')
    print(f'Total sales prices (including tax): ${total_sales_price:,.2f}')


if __name__ == '__main__':
    main()
