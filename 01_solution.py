class Car:
    count  = 0
    def __init__(self, brand, model):
        self._brand = brand
        self.__model = model
        global count
        Car.count += 1
    
    def full_name(self):
        return f"{self._brand} {self.__model}"
    
    def get_name(self):
        return self._brand
    
    def fuel_type(self):
        return "Petrol or Diesel"
    
    @staticmethod
    def general_description():
        return "Cars are means of transport" 
    
    
    @property
    def model(self):
        return self.__model
    
    
    
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
        
    
    def fuel_type(self):
        return "Electricity"
        


my_electric = ElectricCar("Tesla", "Model X", "850KWH")
# print(isinstance(my_electric, Car))
# print(isinstance(my_electric, ElectricCar))

# print(issubclass(Car, ElectricCar))

# print(my_electric.full_name())
# print(my_electric.battery_size)
# print(my_electric.fuel_type())


my_car = Car("Hyundai", "i20")
# print(my_car.model)
# print(Car.general_description())
# my_car.model = "Rolls Royce"
# print(Car.count)
# my_car_two = Car("meow", "peow")
# print(Car.count)
# my_car_three = Car("bhau", "bhau")

# print(Car.count)

# print(my_car)
# print(my_car.get_name())
# print(my_car.model)
# print(my_car.full_name())
# print(my_car.fuel_type())

class Engine:
    def engine_info(self):
        return "This is engine"
    
class Battery:
    def battery_info(self):
        return "This is battery"
    
class ElectricCarTwo(Car, Engine, Battery):
    pass

tesla = ElectricCarTwo("Tesla", "x")

print(tesla.engine_info())
print(tesla.battery_info())