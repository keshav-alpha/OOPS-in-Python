
#oops chapter
class student:
    def __init__(self,name,roll):
           self.name=name
           self.roll=roll

s1=student("Alice",101) 
print(s1.name,s1.roll)   

#program 2
#(class and object)
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius
c=Circle(15)
print("Area:", c.area())
print("Circumference:", c.circumference())       