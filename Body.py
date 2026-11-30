
class Body:
    def __init__(self, mass, heat_capacity, temperature):
        if mass <= 0:
            raise ValueError("Mass must be greater than 0 kg.")
        if heat_capacity <= 0:
            raise ValueError("Heat capacity must be greater than 0.")
        if temperature < 0:
            raise ValueError("Temperature must be 0 or higher.")

        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature

    def add_heat(self, heat):
        delta_temp = heat / (self.mass * self.heat_capacity)
        self.temperature += delta_temp
        return self.temperature


if __name__ == "__main__":
    body1 = Body(100, 0.15, 200)
    print(body1.add_heat(20))
    print(body1.add_heat(-40))

    try:
        Body(0, 0.15, 200)
    except ValueError as error:
        print("Invalid input:", error)

