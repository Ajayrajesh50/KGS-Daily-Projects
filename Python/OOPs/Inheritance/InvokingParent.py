#Invoking a parent class Constructor manually:

class A:
    def __init__(self):
        self.a=10

class B(A):
    def __init__(self):
        super().__init__()
        self.b=20

class C(B):
    def __init__(self):
        super().__init__()
        self.c=30

class D(C):
    def __init__(self):
        super().__init__()       
        self.d=40

d1=D()
print(d1.d)
print(d1.c)
print(d1.b)
print(d1.a)