import math
class Shape:
    def area(self):
        print("Printing Area ...")

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def c_area(self):
        areacircle=math.pi*self.radius**2
        self.area()
        print(f"Area of circle is {areacircle}")
        print()




class Rectangle(Shape):
    def __init__(self,length,breadth):
            self.length=length
            self.breadth=breadth


    def r_area(self):
            arearect=self.length*self.breadth
            self.area()
            print(f"Area of rectangle is {arearect}")
            print()

c1=Circle(5)
r1=Rectangle(2,3)

c1.c_area()
r1.r_area()