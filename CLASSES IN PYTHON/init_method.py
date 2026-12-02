"""
__init__() is a special method that initializes an
 object when it is created from a class.
"""
class Student:
    def __init__(self,name,age):
        print("init created")
        self.name = name          #Name and age are parameters
        self.age = age

    def walking(self):#Method
        print(f"{self.name} who is aged {self.age} can walk")

    

s1 = Student("Panashe",23)

s1.walking()
