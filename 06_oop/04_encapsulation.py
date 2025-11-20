class Car:
    total_car =0

    def __init__(self, brand ,model):
        self.brand = brand
        self.model = model
        Car.total_car += 1


    def full_name(self):
        return f"{self.brand} {self.model}"

    
# encapsulation
    def full_name(self):
        return f"{self.__brand} {self.model}"

        # .......
    


    def fuel_type(self):
        return "petrol or diesel"

         

    
class ElectricCar(Car):
    def __init__(self, brand, model ,battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric charge"

# my_tesla = ElectricCar("tesla", "model S","85kwh")
# print(my_tesla.fuel_type())


safari  = Car("tata", "safari")
safariThree = Car("tata", "nexon")
print(safari.fuel_type())

print(Car.total_car)






# my_car = Car("honda", "corolla")
# print(my_car.brand)
# print(my_car.model)
# print(my_car.full_name())