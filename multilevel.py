class Grandfather:
    def __init__(self,house):
        self.house=house

    def dis1(self):
        print(f"House: {self.house}")
           

class Father(Grandfather):
    def __init__(self, house,car):
        super().__init__(house)
        self.car=car

    def dis2(self):
        self.dis1()
        print(f"Car: {self.car}")    

class son(Father):
    def __init__(self, house, car,bike):
        super().__init__(house, car)
        self.bike=bike

    def dis3(self):
        self.dis2()
        print(f"Bike: {self.bike}") 


S1=son("H1","MARUTI","HONDA")
S1.dis3()           