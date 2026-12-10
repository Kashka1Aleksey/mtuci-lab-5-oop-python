
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from garage import Garage


def main():
    garage = Garage()

    car = Car("BMW", "M5", 2024, 4)
    truck = Truck("Volvo", "FH", 2023, 18000)
    motorcycle = Motorcycle("Ural", "Gear Up", 2022, True)

    garage.add_vehicle(car)
    garage.add_vehicle(truck)
    garage.add_vehicle(motorcycle)

    print("\nВсе транспортные средства в гараже:")
    garage.show_all()

    print("\nПоиск по марке BMW:")
    found_vehicles = garage.find_by_brand("BMW")

    for vehicle in found_vehicles:
        print(vehicle.get_info())

    print("\nУдаление автомобиля:")
    garage.remove_vehicle(car)

    print("\nГараж после удаления:")
    garage.show_all()


if __name__ == "__main__":
    main()
