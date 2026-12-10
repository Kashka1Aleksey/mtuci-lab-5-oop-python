from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle


def main():
    vehicles = [
        Car("BMW", "M5", 2024, 4),
        Truck("Volvo", "FH", 2023, 18000),
        Motorcycle("Ural", "Gear Up", 2022, True)
    ]

    for vehicle in vehicles:
        print(vehicle.get_info())
        print(vehicle.move())
        print()


if __name__ == "__main__":
    main()
