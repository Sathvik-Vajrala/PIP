# python classes, ojects and oops basics are covered.

#1 class and object
class Bike:
    name = ""
    gear = 0

bike1 = Bike()

bike1.gear = 11
bike1.name = "Mountain Bike"

print(f"Name: {bike1.name}, Gears: {bike1.gear} ")

#2 constructor function
class Bike:
   
    def __init__(self, name = "royal enfield gt"):
        self.name = name

bike1 = Bike()
print(bike1.name)

#3 delete object
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("sathvik", 23)
del p1.age
print(p1.name)

#4 creating method in a class
class Person:
  def __init__(self, name):
    self.name = name

  def greet(self):
    print("Hello, my name is " + self.name)

p1 = Person("sathvik")
p1.greet()