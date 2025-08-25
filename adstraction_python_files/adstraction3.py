# Python Practice File: Adstraction 3
# Write your code below
"""
Vehicle Start & Stop

Create an abstract class Vehicle with methods start_engine() and stop_engine().

Implement Car, Bike, Truck.
"""
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass
    @abstractmethod
    def stop_engine(self):
        pass
class Car(Vehicle):
    def start_engine(self):
        print("start vehical")
    def stop_engine(self):
        print("stop vehical")

class bike(Vehicle):
    def start(self):
        print("start vehical")
    def stop(self):
        print("stop vehical")

obj=Car()
obj.start_engine()
obj.stop_engine()

obj1=bike()
obj1.start()
obj1.stop()
