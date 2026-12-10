from models.vehicle import Vehicle


car = Vehicle("Toyota", "Camry", 2022)

car.speed = 60
print("Текущая скорость:", car.speed)

car.speed = -20
print("Скорость после попытки установить отрицательное значение:", car.speed)

car.accelerate(30)
print("После ускорения:", car.speed)

car.brake(100)
print("После торможения:", car.speed)
