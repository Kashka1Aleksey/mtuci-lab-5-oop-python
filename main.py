
from models.vehicle import Vehicle
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle


car = Car("BMW", "M5", 2024, 4)
truck = Truck("Volvo", "FH", 2023, 18000)
motorcycle = Motorcycle("Ural", "Gear Up", 2022, True)

print(car.move())
print(truck.move())
print(motorcycle.move())

try:
    vehicle = Vehicle("Toyota", "Camry", 2022)
except TypeError as error:
    print("Ошибка создания Vehicle:", error)
