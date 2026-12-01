class Employee: 
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print(f"Name: {self.name}")  
        print(f"Name: {self.salary}")  
       

class Manager(Employee):
        def __init__(self, name, salary,department):
             super().__init__(name, salary) 
             self.department=department

        def display_manager(self):
             
             print(f"Department: {self.department}")  

E1=Manager("Arya",500000,"software testing")
E1.display()
E1.display_manager()               