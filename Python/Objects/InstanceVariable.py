class Demo:

    def __init__(self):
        self.a=10
        self.b=20
    def disp(self):
        print(self.a)
        print(self.b)
        self.c=30
        print(self.c)

d1=Demo()

print(d1.a)
print(d1.b)

d1.disp()
print(d1.c)
d1.z=40
print(d1.z)
