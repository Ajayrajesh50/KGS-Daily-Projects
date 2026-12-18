#1.
#2.
#3.
#4.


#1. Single Inheritance
print("1. Single Inheritance\n")
class A:
    def dispA(self):
        print("A")

class B(A):
    def dispB(self):
        print("B")

b1=B()
b1.dispB()
b1.dispA()
print("=========================\n")

#2. multi-level  Inheritance
print("2. multi-level  Inheritance\n")
class A:
    def dispA(self):
        print("A")

class B(A):
    def dispB(self):
        print("B")
class C(B):
    def dispC(self):
        print("C")
class D(C):
    def dispD(self):
        print("D")

D1=D()
D1.dispA()
D1.dispB()
D1.dispC()
D1.dispD()
print("=========================\n")



#4.Multiple  Inheritance
print("4.Multiple  Inheritance\n")
class A:
    def dispB(self):
        print("A")

class B:
    def dispB(self):
        print("B")
class C(A,B):
    def dispA(self):
        print("C")


c1=C()

c1.dispA()
# c1.dispB()   #Error


#3. Heriarchial  Inheritance
print("3. Heriarchial  Inheritance\n")
class A:
    def dispA(self):
        print("A")

class B(A):
    def dispB(self):
        print("B")

class C(A):
    def dispC(self):
        print("C")

b1=B()
c1=C()