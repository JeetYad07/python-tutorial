# Basic Class and Object
# Problem: Create a Car class with attributes like brand and model. 
# Then create an instance of this class.

# class Car:
#     def __init__(self, brand, model):  # __init__() -> constructor, self is use to bind obj 
#         self.brand = brand
#         self.model = model


# my_car = Car("Toyota","Corolla")
# print(my_car.brand)
# print(my_car.model)

# my_new_car = Car("Tata","Punch")
# print(my_new_car.model)
# print(my_new_car.brand)
        
## Class Method and Self
# Problem: Add a method to the Car class that displays the full name of the car (brand and model).
# class Car:
#     def __init__(self, brand, model):  # __init__() -> constructor, self is use to bind obj 
#         self.brand = brand
#         self.model = model

#     def full_name(self):
#         return f"{self.brand} {self.model}"
# my_car = Car("Toyota","Corolla")
# print(my_car.brand)
# print(my_car.full_name())

# Inheritance
# Problem: Create an ElectricCar class that inherits from the Car class and has an additional attribute battery_size.

# class ElectricCar(Car):
#     def __init__(self, brand, model,battery_size):
#         super().__init__(brand, model) 
#         self.battery_size = battery_size

# my_tesla = ElectricCar("Tesla","Model S","85KWH")
# print(my_tesla.model)
# print(my_tesla.full_name())

## Encapsulation
# Problem: Modify the Car class to encapsulate the brand attribute, 
# making it private, and provide a getter method for it.

# class Car:
#     def __init__(self, brand, model):  # __init__() -> constructor, self is use to bind obj 
#         self.__brand = brand # __keyword -> become private
#         self.model = model

#     def get_brand(self):
#         return self.__brand + " !"
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
#     def fuel_type(self):
#         return "Petrol or Diesel"

# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#             return "Electric Charge"

        
# my_car = Car("Tata","Punch")
# print(my_car.fuel_type())
# my_tesla = ElectricCar("Tesla","Model S","89KWH")
# print(my_tesla.fuel_type())

#Polymorphism
# Problem: Demonstrate polymorphism by defining a method fuel_type in both Car
#  and ElectricCar classes, but with different behaviors.

# class Car:
    
#     def __init__(self, brand, model):  # __init__() -> constructor, self is use to bind obj 
#         self.__brand = brand # __keyword -> become private
#         self.model = model

#     def get_brand(self):
#         return self.__brand + " !"
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
#     def fuel_type(self):
#         return "Petrol or Diesel"

# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#             return "Electric Charge"

        
# my_car = Car("Tata","Punch")
# print(my_car.fuel_type())
# my_tesla = ElectricCar("Tesla","Model S","89KWH")
# print(my_tesla.fuel_type())

## Class Variables
# Problem: Add a class variable to Car that keeps track of the number of cars
#  created.

# class Car:
#     total_car = 0
#     def __init__(self, brand, model):  # __init__() -> constructor, self is use to bind obj 
#         self.__brand = brand # __keyword -> become private
#         self.model = model
#         Car.total_car += 1

#     def get_brand(self):
#         return self.__brand + " !"
    
#     def full_name(self):
#         return f"{self.__brand} {self.model}"
#     def fuel_type(self):
#         return "Petrol or Diesel"

# class ElectricCar(Car):
#     def __init__(self, brand, model, battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#             return "Electric Charge"

        
# Car("Tata","Punch")
# # print(my_car.fuel_type())
# ElectricCar("Tesla","Model S","89KWH")
# # print(my_tesla.fuel_type())
# print(f"Total Car: {Car.total_car}")

# Static Method
# Problem: Add a static method to the Car class that returns a general description
#  of a car.

class Car:
    total_car = 0
    def __init__(self, brand, model):  # __init__() -> constructor, self is use to bind obj 
        self.__brand = brand # __keyword -> become private
        self.__model = model
        Car.total_car += 1

    def get_brand(self):
        return self.__brand + " !"
    
    def full_name(self):
        return f"{self.__brand} {self.__model}"
    
    def fuel_type(self):
        return "Petrol or Diesel"

    @staticmethod # object can't use it, only accessed by class
    def general_desc():
         return f"Cars are means of transport"

    @property
    def model(self):
         return self.__model

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
            return "Electric Charge"

# my_tesla = ElectricCar("Tesla","Electric","89KWH")
# print(isinstance(my_tesla,Car)) 
# print(isinstance(my_tesla, ElectricCar))
# my_car = Car("Tata","Punch")
# print(my_car.general_desc())
# print(Car.general_desc())
# ElectricCar("Tesla","Model S","89KWH")
# # print(my_tesla.fuel_type())
# print(f"Total Car: {Car.total_car}")

#Property Decorators
# Problem: Use a property decorator in the Car class to make the model
#  attribute read-only.

# my_car.model = "XUV" # here model property is getting changed
# print(my_car.model)


#Class Inheritance and isinstance() Function
# Problem: Demonstrate the use of isinstance() to check if my_tesla 
# is an instance of Car and ElectricCar.

# Create two classes Battery and Engine, and let the ElectricCar class 
# inherit from both, demonstrating multiple inheritance.

class Battery:
     def battery_info(self):
          return "This is Battery"

class Engine:
     def engine_info(self):
          return "This is Engine"

class ElectricCarTwo(Engine, Battery, Car):
     pass

my_new_tesla = ElectricCarTwo("Tesla","Model S")
print(my_new_tesla.battery_info())
print(my_new_tesla.engine_info())