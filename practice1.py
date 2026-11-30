class dog:
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed

    def display(self):
        print(f"Name:{self.name}")
        print(f"Breed: {self.breed}")
        print()


d1=dog("Tom","Labra")
d2=dog("Sweety","Pomerian")
d3=dog("Holy","German Shepard")
d4=dog("Leo","Labra")
d5=dog("Reo","Pomerian")

d1.display()
d2.display()
d3.display()
d4.display()
d5.display()