# #Without Inheritance
# print("Without Inheritence\n")
# class CargoPlane:
#     def land(self):
#         print("Plane is landing.")
#     def fly (self):
#         print("Plane is flying")
#     def carryc(self):
#         print("Plane carrying cargo")

# class PassengerPlane:
#     def land(self):
#         print("Plane is landing.")
#     def fly (self):
#         print("Plane is flying")
#     def carryp(self):
#         print("Plane carrying Passengers")

# class FighterPlane:
#     def land(self):
#         print("Plane is landing.")
#     def fly (self):
#         print("Plane is flying")
#     def carryw(self):
#         print("Plane carrying Weapons")

# c=CargoPlane()
# p=PassengerPlane()
# f=FighterPlane()

# c.land()
# c.fly()
# c.carryc()
# print()

# p.land()
# p.fly()
# p.carryp()
# print()

# f.land()
# f.fly()
# f.carryw()



#With Inheritance

# class Plane:
#     def fly(self):
        
#         print("Plane is Flying")
#     def land(self):
#         print("Plane is Landing")
#     def takeoff(self):
#         print("Plane is Takeoff")
    

# class Cargo(Plane):
#     def carryc(self):
#         print("Plane carrying Cargo")
        
        
# class Passenger(Plane):
#     def carryp(self):
#         print("Plane carrying Passengers")
# class Fighter(Plane):
#     def carryw(self):
#         print("Plane carrying Weapons")

# c=Cargo()
# p=Passenger()
# f=Fighter()

# c.carryc()
# p.carryp()
# f.carryw()
# print()

# c.fly()
# c.land()
# c.takeoff()
# c.carryc()
# print()

# p.fly()
# p.land()
# p.takeoff()
# p.carryp()
# print()

# f.fly()
# f.land()
# f.takeoff()
# f.carryw()
# print("=================================\n")



#UML
class Animal:
    def eat(self):
        print("Animal is Eating")
    def sleep(self):
        print("Animal is sleeping")
    def breath(self):
        print("Animal is breating")

class Tiger(Animal):
    def eat(self):
        print("Tiger is eating")

class Lion(Animal):
        pass

class Dog(Animal):
    pass

t=Tiger()
l=Lion()
d=Dog()

t.eat()
l.eat()
d.eat()
t.eat()

