# # ENCAPSULATION OOP PRACTICE QUESTIONS

# # 1. Create a Student class where marks are private and accessed using getter method.

# # class Student:
# #     def __init__(self,marks):
# #         self.__marks=marks

# #     def get_marks(self):
# #         print("marks: ",self.__marks)

# # s1=Student(56)
# # s1.get_marks()

# # 2. Create a BankAccount class with private balance and methods to deposit and check balance.

# # class BankAccount:
# #     def __init__(self,balance):
# #         self.__balance=balance
    
# #     def deposit(self,amt):
# #         self.__balance +=amt
# #     def check_balance(self):
# #         print("balance: ",self.__balance)

# # b1=BankAccount(33535353)
# # b1.deposit(53353)
# # b1.check_balance()

# # 3. Create a Person class where age is private and cannot be negative.

# # class Person:
# #     def __init__(self,age):
# #         if age>0:
# #             self.__age=age
# #         else:
# #             print("age can't be negative")
# #     def get_age(self):
# #         print("age: ",self.__age)

# # p1 = Person(6)
# # p1.get_age()


# # 4. Create a User class that hides password and verifies it using a method.

# class User:
#     def __init__(self,password):
#         self.__password=password
    
#     def show_password(self):
#         print("your password: ", self.__password)

# u1  = User("44354435353")
# u1.show_password()



# # 5. Create an Employee class where salary is private and can be increased.

# # class Employee:
# #     def __init__(self,salary):
# #         self.__salary=salary
    
# #     def incr_sal(self):
# #         self.__salary+=5000

# #     def get_sal(self):
# #         print("your salary: ",self.__salary)

# # e1= Employee(335353)
# # e1.get_sal()
# # e1.incr_sal()
# # e1.get_sal()

# # 6. Create a Car class with private speed and methods accelerate and brake.

# class Car:
#     def __init__(self,speed):
#         self.__speed=speed
    
#     def accelerate(self):
#         self.__speed +=10

#     def brake(self):
#         self.__speed=0

#     def get_speed(self):
#         print("speed: ",self.__speed,"km/h")

# c1 = Car(60)
# c1.accelerate()
# c1.brake()
# c1.get_speed()
# c1.accelerate()
# c1.get_speed()
# # 7. Create a Mobile class where battery percentage is private and decreases when used.

# class Mobile:
#     def __init__(self,battery_percentage):
#         self.__battery_percentage=battery_percentage
    
#     def decrease(self):
#         self.__battery_percentage -=5

#     def get_battery_perc(self):
#         print("battery percentage: ",self.__battery_percentage,"%")

# m1 = Mobile(85)
# m1.get_battery_perc()

# # 8. Create an ATM class with hidden PIN and verification method.

# class ATM:
#     def __init__(self,pin):
#         self.__pin=pin
    
#     def verify(self):
#         print("your pin: ",self.__pin)
# a1= ATM(34353)
# a1.verify()

# # 9. Create a Book class where price is private and cannot be negative.

# class Book:
#     def __init__(self,price):
#         if price >0:
#             self.__price=price
#         else:
#             print("can't be negative")
    
# b1=Book(35)

# # 10. Create a Result class where marks list is private and modified using methods.
# class Result:
#     def __init__(self):
#         self.__marks=list()
    
#     def modify(self):
#         self.__marks.append(24)
#         self.__marks.append(45)

#     def get_marks(self):
#         print(self.__marks)

# r1 =Result()
# r1.modify()
# r1.get_marks()