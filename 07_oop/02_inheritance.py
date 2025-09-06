###
# Herencia
###

class Vehicle:
    def vehicle_info(self):
        print("This is a vehicle.")

class Car(Vehicle):
    def car_info(self):
        print("This is a car.")

car = Car()
car.vehicle_info() 
car.car_info()