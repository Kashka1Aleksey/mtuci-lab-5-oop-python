
from models.truck import Truck
from models.motorcycle import Motorcycle


truck = Truck("Volvo", "FH", 2023, 18000)
motorcycle = Motorcycle("Ural", "Gear Up", 2022, True)

print(truck.get_info())
print(motorcycle.get_info())
