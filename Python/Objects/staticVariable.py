class Demo:
    x=10

    def __init__(self):
        self.a=100
        self.b=200

    def disp(self):
        print(self.a)
        print(Demo.x)

d1=Demo()
print(d1.a)
print(d1.b)
d1.disp()

print(Demo.x)
Demo.x=2000
print(Demo.x)