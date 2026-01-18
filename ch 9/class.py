# class creation
class vehicle:
    color = "Black"  #attributes
    petrolordiesel = "petrol" #attributes
    mileage="10" #attributes

    def start ():   #methods
        print("when you press clutch and accelerator then vehicle is started")
# object creation
car = vehicle()
print(car.color)

Bike = vehicle()
print(Bike.color)

aeroplane = vehicle()
print(aeroplane.mileage)
print(aeroplane.petrolordiesel)
# we created one class and 3 object of that class
