from models.vehicle import Vehicle


class Bus(Vehicle):
    def __init__(self, brand, model, year, passenger_capacity, route_number):
        super().__init__(brand, model, year)
        self.passenger_capacity = passenger_capacity
        self.route_number = route_number

    def get_info(self):
        return (
            f"{super().get_info()}, "
            f"вместимость: {self.passenger_capacity} пассажиров, "
            f"номер маршрута: {self.route_number}"
        )

    def move(self):
        return f"Автобус движется по маршруту №{self.route_number}"
