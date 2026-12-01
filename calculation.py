class calculation:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2

    def addition(self):
        print(f"Addition of these number is {self.num1+self.num2}")

    def subtraction(self):
            if self.num1>self.num2:
                print(f"Subtraction of these number is {self.num1-self.num2}")
            else:
                print(f"Subtraction of these number is {self.num2-self.num1}") 
                     

    def multiplication(self):
            print(f"multiplication of these number is {self.num1*self.num2}")

    def division(self):
            if self.num1>self.num2:
                print(f"Division of these number is {self.num1/self.num2}") 
            else: 
                print(f"Division of these number is {self.num2/self.num1}")       

s1=calculation(2,5)
s1.addition()            
s1.subtraction()
s1.multiplication()
s1.division()