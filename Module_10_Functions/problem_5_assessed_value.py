def assessed_value(county, market_value):
    county = county.strip().lower()
    if county == 'cook':
        percent = 0.90
    elif county in ('dupage', 'du page'):
        percent = 0.80
    elif county == 'mchenry':
        percent = 0.75
    elif county == 'kane':
        percent = 0.60
    else:
        percent = 0.70
    return market_value * percent


def main():
    total_market = 0
    total_assessed = 0
    again = input('Enter a home? (Yes or No): ').strip().lower()
    while again == 'yes':
        county = input('County: ')
        market = float(input('Home market value: $'))
        assessed = assessed_value(county, market)
        total_market += market
        total_assessed += assessed
        print(f'{county} - Assessed value: ${assessed:,.2f}')
        again = input('Enter another home? (Yes or No): ').strip().lower()
    print(f'Total market values: ${total_market:,.2f}')
    print(f'Total assessed values: ${total_assessed:,.2f}')


if __name__ == '__main__':
    main()
