# ABSTRACTION OOPS PRACTICE QUESTIONS IN PYTHON

# 1. Create an abstract class Animal with abstract method sound() and implement it in Dog class.

# from abc import ABC, abstractmethod


# class AbstractClassName(ABC):
#     @abstractmethod
#     def abstract_method_name(self):


#         pass


from abc import ABC, abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
# class Dog(Animal):
#     def sound(self):
#         print("dog barks")

# d1=Dog()
# d1.sound()





















# 2. Create an abstract class Shape with abstract method area() and implement it in Rectangle class.

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self,len,br):
#         pass

# class Rectangle(Shape):
#     def area(self,len,br):
#         print("area: ",len*br)
    
# rect1=Rectangle()
# rect1.area(5,4)


# 3. Create an abstract class Bank with abstract method interest_rate() and implement it in SBI class.

# class Bank(ABC):
#     @abstractmethod
#     def interest_rate(self,rate):
#         pass

# class SBI(Bank):
#     def interest_rate(self,rate):
#         print("interest rate: ",rate)


# 4. Create an abstract class Vehicle with abstract method speed() and implement it in Car class.

# class Vehicle(ABC):
#     @abstractmethod
#     def speed(self,speed):
#         pass
# class Car(Vehicle):
#     def speed(self,speed):
#         print("Speed of car is: ",speed,"km/h")

# car1=Car()
# car1.speed(64)

# 5. Create an abstract class Employee with abstract method salary() and implement it in Developer class.

# class Employee(ABC):
#     @abstractmethod
#     def salary(self,sal):
#         pass
# class Developer(Employee):
#     def salary(self,sal):
#         print("salary is: ",sal)

# dev1=Developer()
# dev1.salary(4455445)

# 6. Create an abstract class Payment with abstract method pay(amount) and implement it in UPI class.

# class Payment(ABC):
#     @abstractmethod
#     def pay(self,amount):
#         pass
# class UPI(Payment):
#     def pay(self,amount):
#         print("amount tranferred: ",amount)

# p1=UPI()
# p1.pay(545454545)
# # 7. Create an abstract class Mobile with abstract method features() and implement it in Samsung class.

# class Mobile(ABC):
#     @abstractmethod
#     def features(self,ram,android):
#         pass
# class Samsung(Mobile):
#     def features(self,ram,android):
#         print("Samsung's ram and version is: ",ram,android)

# s1=Samsung()
# s1.features(16,15)


# # 8. Create an abstract class Course with abstract method duration() and implement it in PythonCourse class.

# class Course(ABC):
#     @abstractmethod
#     def duration(self,name,duration):
#         pass

# class PythonCourse(Course):
#     def duration(self,name,duration):
#         print("course name is :",name," duration of the course is: ",duration," weeks")

# c1=PythonCourse()
# c1.duration("python full stack",14)

# # 9. Create an abstract class Food with abstract method price() and implement it in Pizza class.

# class Food(ABC):
#     @abstractmethod
#     def price(self,amt):
#         pass

# class Pizza(Food):
#     def price(self,amt):
#         print("Price is: Rs.",amt)

# p1=Pizza()
# p1.price(99)
# # 10. Create an abstract class Electronics with abstract method warranty() and implement it in Laptop class.

# class Electronics(ABC):
#     @abstractmethod
#     def warranty(self,months_passed):
#         pass

# class Laptop(Electronics):
#     def warranty(self,months_passed):
#         if months_passed >12:
#             print("Warranty Expired")
#         else:
#             print("Still under warranty : months left: ",12-months_passed)

# l1=Laptop()
# l1.warranty(2)
# import re
# text = "apple, banana; cherry orange"
# result = re.split(r"[  ,;]+", text)  # split by space, comma, or semicolon
# print(result)







