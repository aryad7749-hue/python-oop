class person:
    dept="Comp"
    def __init__(self,name,age):
        self.name=name
        self.age=age

p1=person("Arya",20)
p1_name=p1.name
p1_age=p1.age
print(f"Name:{p1.name}") 
print(f"Age: {p1_age}")       
print(f"dept: {p1.dept}")
