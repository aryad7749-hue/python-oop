class Car:
    def __init__(self,name,brand,color,year):
        self.name=name
        self.brand=brand
        self.color=color
        self.year=year

    def display(self):
        if self.year<2000:
            print(f"Name: {self.name} (should go in scrap)")
        else:
            print(f"Name: {self.name}")

        print(f"Brand: {self.brand}")
        print(f"Colour: {self.color}")
        print(f"Year: {self.year}")
        print()


c1=Car("Swift","Maruti","Red",2015)
c2=Car("Alto 800","Maruti","White",1998)
c3=Car("Creta","Hyundai","Black",2022)
c4=Car("Nano","Tata","Yellow",2009)
c5=Car("Santro","Hyundai","Silver",1999)

c1.display()
c2.display()
c3.display()
c4.display()
c5.display()
