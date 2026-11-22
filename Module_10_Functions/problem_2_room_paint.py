def wall_square_footage(length, width, height):
    return 2 * length * height + 2 * width * height


def ceiling_area(length, width):
    return length * width


def main():
    again = input('Enter a room? (Yes or No): ').strip().lower()
    while again == 'yes':
        length = float(input('Room length (feet): '))
        width = float(input('Room width (feet): '))
        height = float(input('Room height (feet): '))
        walls = wall_square_footage(length, width, height)
        gallons = walls / 50
        ceiling = ceiling_area(length, width)
        ceiling_gallons = ceiling / 50
        print(f'Wall area: {walls:.2f} square feet')
        print(f'Wall paint needed: {gallons:.2f} gallons')
        print(f'Ceiling/floor area (bonus): {ceiling:.2f} square feet')
        print(f'Ceiling paint/floor varnish (bonus): {ceiling_gallons:.2f} gallons')
        again = input('Enter another room? (Yes or No): ').strip().lower()
    print('Program finished.')


if __name__ == '__main__':
    main()
