
class Body:
    def __init__(self, mass, heat_capacity,temperature):

        self.mass= mass
        self.temperature = temperature
        self.heat_capacity= heat_capacity

        if mass<= 0:
            print('Mass must be greater than 0 kg')
        if  heat_capacity <=0:
             print(' Heat capacity must be greater than 0')
        if temperature < 0:
             print('Temperature must be 0 or higher')





