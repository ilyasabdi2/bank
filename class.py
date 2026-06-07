class Student:
    def __init__(self,name,age,student_no,course):
        self.name= name
        self.age= age
        self.student_no =student_no
        self.course= course 

    def study(self,unit):
     print(f"{self.name} Studies {unit}")

    def sleep(self,time):
        print(f"{self.name} sleeps at {time}")

    def eats(self,food):
           print(f"{self.name} eats {food}")

    def get_details(self):
        print("User details")
        print(f"Name:{self.name} - Age:{self.age} - Student_No:{self.student_no} - Course:{self.course}")
        print("---------------------------------")




#object 1
student1=Student("Elyas",20,"S100","Copm science")
print(type(student1))
print(student1)
student1.get_details()
student1.study("OPP")
student1.sleep("10pm")
student1.eats("Apple")

#Object 2
student2=Student("Alex",24,"S101","Data science")
print(type(student2))
print(student2)
student2.get_details()
student2.study("Data sceince")
student2.sleep("8pm")
student2.eats("Banana")






