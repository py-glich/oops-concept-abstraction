# Python Practice File: Adstraction 2
# Write your code be
"""
Employee Payroll System

Abstract class Employee with calculate_salary().

Implement FullTimeEmployee, PartTimeEmployee, Intern.
"""
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def calculate_salary(self):
        print("Salary of full time employ 2000")
class PartTimeEmployee(Employee):
    def calculate_salary(self):
        print("Salary of full time employ 1000")
class Intern(Employee):
    def calculate_salary(self):
        print("Salary of full time employ 500")

obj1=FullTimeEmployee()
obj1.calculate_salary()

obj2=PartTimeEmployee()
obj2.calculate_salary()

obj3=Intern()
obj3.calculate_salary()
