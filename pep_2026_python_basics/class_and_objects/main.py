# 1. Create a simple class with one attribute and print its value.
# class Person:
#     def __init__(self, name):
#         self.name = name

# p = Person("Alice")
# print(p.name)

# 2. Create a class with a method that prints a message.
# class Greeting:
#     def say_hello(self):
#         print("Hello")

# g = Greeting()
# g.say_hello()

# 3. Create a class with two attributes set using constructor.
# class Car:
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year

# c = Car("Toyota", 2022)
# print(c.brand, c.year)

# 4. Create a class with a method that returns the sum of two numbers.
# class Calculator:
#     def add(self, a, b):
#         return a + b

# calc = Calculator()
# print(calc.add(4, 6))

# 5. Create a class variable shared by all objects.
# class Student:
#     school = "ABC School"

# s1 = Student()
# s2 = Student()
# print(s1.school)
# print(s2.school)

# 6. Create a class that counts number of objects created.
# class Counter:
#     count = 0
#     def __init__(self):
#         Counter.count += 1

# c1 = Counter()
# c2 = Counter()
# print(Counter.count)

# 7. Create a class with a private attribute.
# class Bank:
#     def __init__(self, balance):
#         self.__balance = balance

#     def get_balance(self):
#         return self.__balance

# b = Bank(1000)
# print(b.get_balance())

# 8. Create a class with a class method.
# class Company:
#     name = "TechCorp"

#     @classmethod
#     def get_name(cls):
#         return cls.name

# print(Company.get_name())

# 9. Create a class with a static method.
# class Math:
#     @staticmethod
#     def multiply(a, b):
#         return a * b

# print(Math.multiply(3, 5))

# 10. Demonstrate inheritance.
# class Animal:
#     def speak(self):
#         return "Sound"

# class Dog(Animal):
#     pass

# d = Dog()
# print(d.speak())

# 11. Override a method in child class.
# class Animal:
#     def speak(self):
#         return "Sound"

# class Cat(Animal):
#     def speak(self):
#         return "Meow"

# c = Cat()
# print(c.speak())

# 12. Use super() in inheritance.
# class Person:
#     def __init__(self, name):
#         self.name = name

# class Employee(Person):
#     def __init__(self, name, salary):
#         super().__init__(name)
#         self.salary = salary

# e = Employee("John", 50000)
# print(e.name, e.salary)

# 13. Demonstrate multiple inheritance.
# class A:
#     def method_a(self):
#         return "A"

# class B:
#     def method_b(self):
#         return "B"

# class C(A, B):
#     pass

# obj = C()
# print(obj.method_a(), obj.method_b())

# 14. Create a class with str method.
# class Book:
#     def __init__(self, title):
#         self.title = title

#     def __str__(self):
#         return self.title

# b = Book("Python")
# print(b)

# 15. Create a class with a destructor.
# class Demo:
#     def __del__(self):
#         print("Object destroyed")

# d = Demo()
# del d

# 16. Create a property using @property decorator.
# class Circle:
#     def __init__(self, radius):
#         self._radius = radius

#     @property
#     def radius(self):
#         return self._radius

# c = Circle(7)
# print(c.radius)

# 17. Add setter method to property.
# class Circle:
#     def __init__(self, radius):
#         self._radius = radius

#     @property
#     def radius(self):
#         return self._radius

#     @radius.setter
#     def radius(self, value):
#         self._radius = value

# c = Circle(5)
# c.radius = 10
# print(c.radius)

# 18. Create an abstract class.
# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Square(Shape):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return self.side * self.side

# s = Square(4)
# print(s.area())

# 19. Implement operator overloading.
# class Number:
#     def __init__(self, value):
#         self.value = value

#     def __add__(self, other):
#         return Number(self.value + other.value)

# n1 = Number(5)
# n2 = Number(3)
# n3 = n1 + n2
# print(n3.value)

# 20. Create a class with composition.
# class Engine:
#     def start(self):
#         return "Engine started"

# class Car:
#     def __init__(self):
#         self.engine = Engine()

#     def start_car(self):
#         return self.engine.start()

# c = Car()
# print(c.start_car())