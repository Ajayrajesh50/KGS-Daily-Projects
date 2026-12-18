# class calculator:
#     def __init__(self):
#         self.a=10
#         self.b=20

#     def add(self):
#         x=100
#         y=200
#         z=x+y
#         print(z)

# c1=calculator()
# print(c1.a)
# print(c1.b)
# print(c1.add())

#2. No parameter with return value

# class calculator:
#     def __init__(self):
#         self.a=10
#         self.b=20

#     def add(self):
#         x=100
#         y=200
#         z=x+y
#         return z

# c1=calculator()
# print(c1.a)
# print(c1.b)
# r1=c1.add()
# print(r1)


# 3. with parameter no return value

# class calculator:
#     def __init__(self):
#         self.a=10
#         self.b=20

#     def add(self,x,y):
#         z=x+y
#         print(z)

# c1=calculator()

# n1=100
# n2=200
# c1.add(n1,n2)
# c1.add(10,20)

#4. parameter with Return value

class calculator:
    def __init__(self):
        self.a=20
        self.b=20

    def add(self,x,y):
        z=x+y
        return z

c1=calculator()
r1=c1.add(10,20)
print(r1)
