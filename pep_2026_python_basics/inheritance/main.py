 2. Create a class Person that stores name, inherit it into Employee that stores salary, 
#    then inherit it into Manager that stores department and display all details.

 

# 3. Create a class Animal with an eat() method, inherit it into Dog with a bark() method, 
#    then inherit it into Puppy with a play() method.

# 4. Create a class Device that turns on, inherit it into Mobile that can make calls, 
#    then inherit it into Smartphone that can run apps.

# 5. Create a class Account with balance, inherit it into SavingsAccount that adds interest, 
#    then inherit it into PremiumAccount that adds bonus features.

# 6. Create a class Shape, inherit it into Rectangle to calculate area, 
#    then inherit it into ColoredRectangle that adds color information.

# 7. Create a class School that displays school name, inherit it into Teacher that shows subject, 
#    then inherit it into MathTeacher that teaches mathematics.

# 8. Create a class Computer that runs programs, inherit it into Laptop that is portable, 
#    then inherit it into GamingLaptop that runs high-end games.

# 9. Create a class User that can login, inherit it into Admin that manages users, 
#    then inherit it into SuperAdmin that controls the entire system.

# 10. Create a class Course that shows course details, inherit it into OnlineCourse that runs on a platform, 
#     then inherit it into LiveCourse that includes live session timing.


 #1. Create a parent class Payment and child classes UPI, CreditCard, and Cash. 
#    Implement a method in Payment to pay amount and specific methods in each child for payment type.

# class Payment:
#     def __init__(self,amount):
#         self.amount=amount

#     def pay_amount(self):
#         print(f"{self.amount} successfully paid")

# class UPI(Payment):
#     def __init_(self,amount):
#         super().__init__(amount)
    
#     def pay_amount(self):
#         print(f"{self.amount} paid successfully through UPI")

# class CreditCard(Payment):
#     def __init__(self,amount):
#         super().__init__(amount)
    
#     def pay_amount(self):
#         print(f"{self.amount} paid successfully through Credit Card")

# class Cash(Payment):
#     def __init__(self,amount):
#         super().__init__(amount)
    
#     def pay_amount(self):
#         print(f"{self.amount} paid sucessfully through Cash")

# my_payment= Cash(20000)
# print(my_payment.amount)
# my_payment.pay_amount()
# Cash.mro()







# 2. Create a parent class Notification and child classes Email, SMS, and Push. 
#    Implement a general send method and specific send methods for each notification type.

# class Notification:
#     def send_notification(self):
#         print(f"notification sent")

# class Email(Notification):
#     def send_notification(self):
#         print(f"Email successfully sent")

# class SMS(Notification):
#     def send_SMS(self):
#         print("SMS successfully sent")
    
# class Push(Notification):
#     def push_message(self):
#         print("Your message pushed successfully")

# obj = Notification()
# obj.send_notification()
# obj2 = Push()
# obj2.push_message()






# 3. Create a parent class Exam and child classes OnlineExam and OfflineExam. 
#    Add functionality for starting the exam and special features for each exam mode.

# class Exam:
#     def startExam(self):
#         print("Exam started")
    
# class OnlineExam(Exam):
#     def device_permissions(self):
#         print("All permissions given")
    
#     def turn_on_camera(self):
#         print("Webcam turned on")

#     def finish_exam(self):
#         print("Exam completed successfully")

# class OfflineExam(Exam):
#     def fill_details(self):
#         print("Details filled.")
    
#     def submit_paper(self):
#         print("Exam paper submitted successfully")

# exam = OnlineExam()
# exam.startExam()
# exam.turn_on_camera()
# exam.finish_exam()


# 4. Create a parent class Transport and child classes Train, Flight, and Ship. 
#    Implement common travel method and specialized travel methods for each transport type.

# class Transport:
#     def __init__(self,travel_method):
#         self.travel_method=travel_method
    
#     def show_travel_method(self):
#         print(f"Chosen travel method: {self.travel_method}")

# class Train(Transport):
#     def __init__(self):
#         super().__init__("train")

#     def choose_depart_station(self,depart_station):
#         self.depart_station=station

#     def choose_destination(self,destination):
#         self.destination=destination

#     def show_travel_info(self):
#         print(f"Destination: {self.destination}, departure_station: {self.depart_station}")


# class Flight(Transport):
#     def __init__(self):
#         super().__init__("flight")
    
#     def choose_depart_station(self,depart_airport):
#         self.depart_airport=depart_airport

#     def choose_destination(self,destination):
#         self.destination=destination
    
#     def show_travel_info(self):
#         print(f"Destination: {self.destination}, departure_station: {self.depart_airport}")

# class Ship(Transport):
#     def __init__(self):
#         super().__init__("ship")
#     def choose_depart_port(self,depart_port):
#         self.depart_port=depart_port
    
#     def choose_destination_port(self,destination):
#         self.destination=destination
    
#     def show_travel_info(self):
#         print(f"Destination: {self.destination}, departure_port: {self.depart_port}")

# obj = Ship()
# obj.choose_depart_port("Vishakhapatnam")
# obj.choose_destination_port("Mumbai")
# obj.show_travel_info()


# 5. Create a parent class Employee and child classes HR, Engineer, and Sales. 
#    Implement attendance functionality and specific job-related methods in each child.

# class Employee:
#     def __init__(self,name):
#         self.name=name

#     def mark_attendence(self):
#         print(f"Your Attendence Successfully Marked")

# class HR(Employee):
#     def __init__(self,name):
#         super().__init__(name)

#     def role(self):
#         print("HR's role is to manage to human resources of the company")

# class Engineer(Employee):
#     def __init__(self,name,department):
#         super().__init__(name)
#         self.department=department

#     def department(self):
#         print(f"{self.name} is from {self.department}")

# class Sales(Employee):
#     def __init__(self,name):
#         super().__init__(name)
    
#     def total_sales_made(self):
#         print("todays total sales: 200000")


# obj = Sales("Aman")
# obj.total_sales_made()
# 6. Create a parent class Order and child classes FoodOrder, GroceryOrder, and MedicineOrder. 
#    Add order placement method and specialized processing methods for each order type.

# class Order:
#     def __init__(self,order_type):
#         self.order_type=order_type
    
#     def place_order(self):
#         print("Order Successfully Placed")

# class FoodOrder(Order):
#     def __init__(self):
#         super().__init__("food_order")

#     def print_menu(self):
#         print("Biryani: 300rs \n Fried-rice: 150rs \n Choco Cake: 429rs \n Butter Naan: 10rs \n Kadai Paneer: 179rs")
    
#     def select_item(self,item):
#         self.item=item
    
#     def order_details(self):
#         print(f"Item chosen: {self.item} ")

# class GroceryOrder(Order):
#     def __init__(self):
#         super().__init__("grocery_order")
#         self.item_list=["sugar","rice","oil","shampoo","walnuts"]

#     def choose_item(self,item):
#         if item in self.item_list:
#             print("Available ",item)
#         else:
#             print("NOt Available")

    
# class MedicineOrder(Order):
#     def __init__(self):
#         super().__init__("medicine_order")
        
#     def medicines(self):
#         print("medicines are available")

# obj= GroceryOrder()
# obj.choose_item("water")
# obj.choose_item("rice")
# obj.place_order()


# 7. Create a parent class Content and child classes Blog, Video, and Podcast. 
#    Implement content publishing and specialized creation methods in each content type.


# class Content:
#     def __init__(self,content_type):
#         self.content_type=content_type

#     def publish_content(self):
#         print("Content publiished successfully")


# class Blog(Content):
#     def __init__(self):
#         super().__init__("blog")
    
#     def writeBlog(self):
#         print("Blog written")
    
#     def formatBlog(self):
#         print("Blog formatted")

    
# class Video(Content):
#     def __init__(self):
#         super().__init__("video")
    
#     def record(self):
#         print("recording started")
#     def pause(self):
#         print("recording paused")

#     def stop(self):
#         print("recording completed")

#     def edit(self):
#         print("video edited")
    
# class Podcast:
#     def __init__(self):
#         super().__init__("podcast")
    
#     def record(self):
#         print("podcast recorded")
    

# obj = Video()
# obj.record()
# obj.pause()
# obj.stop()
# obj.publish_content()


        
# 8. Create a parent class Ticket and child classes MovieTicket, BusTicket, and FlightTicket. 
#    Add ticket booking functionality and special booking details for each ticket type.

# class Ticket:
#     def __init__(self,booking_type):
#         self.booking_type=booking_type

#     def confirm_booking(self):
#         print("Success")

# class MovieTicket(Ticket):
#     def __init__(self):
#         super().__init__("movie_ticket")
    
#     def searchMovie(self,name):
#         print("Movie availabe")
    
#     def select_time(self,time):
#         print(time, "slot is available")

# class BusTicket(Ticket):
#     def __init__(self):
#         super().__init__("bus_ticket")
    
#     def destination(self,dest):
#         self.dest=dest
    
#     def location(self,location):
#         self.location=location
    
#     def details(self):
#         print(f"Destination: {self.destination} location: {self.location}")

# class FlightTicket(Ticket):
#     def __init__(self):
#         super().__init__("flight_ticket")
        
#     def destination(self,dest):
#         self.dest=dest
    
#     def location(self,location):
#         self.location=location
    
#     def details(self):
#         print(f"Destination: {self.destination} location: {self.location}")

# obj = Ticket("flight ticket")
# obj.confirm_booking()


# # 9. Create a parent class File and child classes PDF, ImageFile, and AudioFile. 
# #    Implement file opening method and specialized actions for each file type.

# class File:
#     def __init__(self,file_type):
#         self.file_type=file_type
    
#     def open(self):
#         print("file opened")

# class PDF(File):
#     def __init__(self):
#         super().__init__("pdf")
    
#     def edit(self):
#         print("Your pdf edited")
    
#     def rename(self,name):
#         print(f"File renamed to : {name}")

# class ImageFile(File):
#     def __init__(self):
#         super().__init__("image file")

#     def edit(self):
#         print("image edited")
    
#     def share(self):
#         print("share your image using whatsapp, gmail, drive")

# class AudioFile(File):
#     def __init__(self):
#         super().__init__("audio file")

#     def play(self):
#         print("playing your audio")
#     def pause(self):
#         print(" Audio paused")
#     def trim(self):
#         print("audio trimmed")

# obj = AudioFile()
# obj.play()
# obj.pause()
# obj.trim()



# 10. Create a parent class Service and child classes Cleaning, Repair, and Delivery. 
#     Implement service request functionality and specialized service methods for each service type.

# class Service:
#     def __init__(self,functionality):
#         self.name=functionality

#     def request_for(self):
#         print("User requested for : ",self.functionality)
    
# class Cleaning(Service):
#     def __init__(self,functionality):
#         super().__init__(functionality)
    
#     def printCharges(self):
#         print(f"Room cleaning: Rs. 600 \n Car Cleaning: Rs.400 \n Garden Cleaning: Rs.550")

#     def check_service_availability(self):
#         print(f"Yes cleaning service Available")

# class Repair(Service):
#     def __init__(self,functionality):
#         super().__init__(functionality)
    
#     def printCharges(self):
#         print(f"TV repair: negotiable   Car_repair = 800(excluding parts prices)")

#     def check_service_availability(self):
#         print(f"No car repair service currently unavailable")

# class Deliver(Service):
#     def __init__(self,functionality):
#         super().__init__(functionality)

#     def place_order(self,item1,item2,item3):
#         print(f"Your order for items {item1},{item2},{item3} has been successfully placed")

# obj = Deliver("deliver")
# obj.place_order("milk","coffee","bread")
