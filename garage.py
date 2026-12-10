
class Garage:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)
        print(f"Транспорт добавлен: {vehicle}")

    def remove_vehicle(self, vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)
            print(f"Транспорт удалён: {vehicle}")
        else:
            print("Транспорт не найден")

    def show_all(self):
        if not self.vehicles:
            print("Гараж пуст")
        else:
            for vehicle in self.vehicles:
                print(vehicle.get_info())

    def find_by_brand(self, brand):
        found = []

        for vehicle in self.vehicles:
            if vehicle.brand.lower() == brand.lower():
                found.append(vehicle)

        return found
