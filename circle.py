
import math
class Circle:
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        area_circle=2*math.pi*self.radius**2
        print(f"AREA OF CIRCLE {area_circle}") 

    def perimeter(self):
        perimeter_circle=2*math.pi*self.radius
        print(f"PERIMETER OF CIRCLE {perimeter_circle}")

c1=Circle(5) 

c1.area()
c1.perimeter()

