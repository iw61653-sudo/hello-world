# Module 15 - Problem 2
# Car and Sportcar pricing

class Car:
    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        return self.sticker_price() * 0.90

class Sportcar(Car):
    def SportWheels(self, option):
        return 1000 if option == 'Y' else 0

    def SportEngine(self, option):
        return 3000 if option == 'Y' else 0

    def SportInterior(self, option):
        return 2000 if option == 'Y' else 0

    def updated_price(self, wheels, engine, interior):
        return (self.discount_price() + self.SportWheels(wheels)
                + self.SportEngine(engine) + self.SportInterior(interior))

car1 = Car('Toyota', 'Camry', 30000)
car2 = Car('Honda', 'Civic', 25000)
sportcar1 = Sportcar('Ford', 'Mustang', 40000)
sportcar2 = Sportcar('Chevrolet', 'Camaro', 45000)

for car in [car1, car2]:
    print(f'\nCar: {car.make()} {car.model()}')
    print(f'Sticker price: ${car.sticker_price():,.2f}')
    print(f'Discount price: ${car.discount_price():,.2f}')

for car in [sportcar1, sportcar2]:
    print(f'\nSportcar: {car.make()} {car.model()}')
    print(f'Sticker price: ${car.sticker_price():,.2f}')
    print(f'Discount price: ${car.discount_price():,.2f}')
    print('Wheels Engine Interior Updated price')
    for wheels in ['N', 'Y']:
        for engine in ['N', 'Y']:
            for interior in ['N', 'Y']:
                price = car.updated_price(wheels, engine, interior)
                print(f'{wheels:6} {engine:6} {interior:8} ${price:,.2f}')
