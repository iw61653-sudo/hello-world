def forecast_sales(month, sales):
    month = month.strip().lower()[:3]
    if month in ('jan', 'feb', 'mar'):
        percent = 0.10
    elif month in ('apr', 'may', 'jun'):
        percent = 0.15
    elif month in ('jul', 'aug', 'sep'):
        percent = 0.20
    elif month in ('oct', 'nov', 'dec'):
        percent = 0.25
    else:
        return None
    return sales * (1 + percent)


def main():
    again = input('Enter a sales record? (Yes or No): ').strip().lower()
    while again == 'yes':
        last_name = input('Last name: ')
        month = input('Month (e.g., Jan): ')
        sales = float(input('Current sales: $'))
        forecast = forecast_sales(month, sales)
        if forecast is None:
            print('Invalid month. Record not calculated.')
        else:
            print(f'{last_name} - Next month forecast: ${forecast:,.2f}')
        again = input('Enter another sales record? (Yes or No): ').strip().lower()
    print('Program finished.')


if __name__ == '__main__':
    main()
