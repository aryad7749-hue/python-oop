class college:
    def __init__(self,college,course_name,duration):
        self.college=college
        self.course_name=course_name
        self.duration=duration
    def display(self):
        print(f"Name of college : {self.college}")
        print(f"Course name: {self.course_name}")
        print(f"Duration : {self.duration}")    



c1=college("Saraswati","BE",4)

c1.display()