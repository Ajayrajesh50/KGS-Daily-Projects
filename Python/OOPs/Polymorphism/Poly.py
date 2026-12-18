class Plane:
    def fly(self):
        print("Plane is Flying")
    def land(self):
        print("Plane is Landing")
    def takeoff(self):
        print("Plane is Takeoff")
    

class Cargo(Plane):
    def fly(self):
        print("cargo is Flying")
    def land(self):
        print("cargo is Landing")
    def takeoff(self):
        print("cargo is Takeoff")
    
        
class Passenger(Plane):
    def fly(self):
        print("Passenger is Flying")
    def land(self):
        print("Passenger is Landing")
    def takeoff(self):
        print("Passenger is Takeoff")
    

class Fighter(Plane):
    def carryw(self):
        print("Plane carrying Weapons")

c=Cargo()
p=Passenger()

def allowPlane(ref):
    ref.land()
    ref.fly()
    ref.takeoff()

allowPlane(c)
allowPlane(p)
print("===========================\n")




#2.Duck  Typing Polymorphism without Inheritance
print("2.Duck  Typing Polymorphism without Inheritance")
class Plane:
    def fly(self):
        print("Plane is Flying")
    def land(self):
        print("Plane is Landing")
    def takeoff(self):
        print("Plane is Takeoff")
    

class Cargo:
    def fly(self):
        print("cargo is Flying")
    def land(self):
        print("cargo is Landing")
    def takeoff(self):
        print("cargo is Takeoff")
    
        
class Passenger:
    def fly(self):
        print("Passenger is Flying")
    def land(self):
        print("Passenger is Landing")
    def takeoff(self):
        print("Passenger is Takeoff")
    

class Fighter(Plane):
    def carryw(self):
        print("Plane carrying Weapons")
p1=Plane()
c=Cargo()
p=Passenger()

def allowPlane(ref):
    ref.land()
    ref.fly()
    ref.takeoff()

allowPlane(c)
allowPlane(p)
allowPlane(p1)