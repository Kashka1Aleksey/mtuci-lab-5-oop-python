from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from models.bus import Bus
from garage import Garage


def main():
    garage = Garage()

    car = Car("BMW", "M5", 2024, 4)
    truck = Truck("Volvo", "FH", 2023, 18000)
    motorcycle = Motorcycle("Ural", "Gear Up", 2022, True)
    bus = Bus("ЛиАЗ", "5292", 2024, 100, 25)

    vehicles = [car, truck, motorcycle, bus]

    print("Все транспортные средства:")
    for vehicle in vehicles:
        print(vehicle.get_info())
        print(vehicle.move())
        print()

    print("Добавление транспорта в гараж:")
    for vehicle in vehicles:
        garage.add_vehicle(vehicle)

    print("\nСодержимое гаража:")
    garage.show_all()


if __name__ == "__main__":
    main()
