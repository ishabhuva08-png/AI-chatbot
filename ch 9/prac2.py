# create a class laptop with attributes: brand,RAM,price,create 2 objects with different values.
class laptop:
    brand ="default"
    RAM = "default 16gb"
    price = "default 1 lakh"

laptop1 = laptop()
laptop1.brand = "Dell"
laptop1.RAM = "8gb"
laptop1.price = "10k"
print("Laptop brand - ",laptop1.brand)
print("Laptop RAM - ",laptop1.RAM)
print("Laptop price - ",laptop1.price)

laptop2 = laptop()
laptop2.brand = "macbook"
laptop2.RAM = "15gb"
laptop2.price = "20k"
print("Laptop brand - ",laptop2.brand)
print("Laptop RAM - ",laptop2.RAM)
print("Laptop price - ",laptop2.price)