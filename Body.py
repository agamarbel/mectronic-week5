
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

    def add_heat(self,heat ):
        delta_temp= heat/(self.mass* self.heat_capacity)
        self.temperature = self.temperature + delta_temp
        return self.temperature

if __name__ =="__main__":
    body1=  Body(100,0.15,200)
    print(body1.add_heat(20))
    print(body1.add_heat(-40))

