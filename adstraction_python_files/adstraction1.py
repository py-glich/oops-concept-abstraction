# Python Practice File: Adstraction 1
# Write your code below
"""
Shape Area & Perimeter

Create an abstract class Shape with abstract methods area() and perimeter().

Implement subclasses: Circle, Rectangle.
"""
from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self,*args):
        pass

    @abstractmethod
    def parimeter(self,*args):
        pass

class Circle(shape):

    def area(self,r):
        self.radius=r
        Area=(3.142)*self.radius**2
        print(Area)

    def parimeter(self):
        circum=(3.142)*self.radius
        print(circum)

class Rectangle(shape):
    def area(self,r):
        self.r=r
        print("hello",self.r)
    def parimeter(self):
        circum=(3.142)*self.r
        print(circum)


obj1=Circle()
obj1.area(56)
obj1.parimeter()

obj=Rectangle()
obj.area(50)
obj.parimeter()





