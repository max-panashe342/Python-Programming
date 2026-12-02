class Person:
    def eating(self):
        print("A person can eat")


    def walking(self):
        print("A person can walk")

p1 = Person()
p2 = Person()

Person.eating(p1)
Person.walking(p1)
print()
p1.eating()
p2.walking()
