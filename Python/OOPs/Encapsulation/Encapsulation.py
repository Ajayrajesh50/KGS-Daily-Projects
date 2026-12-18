#ENcapsulation
#Property function  in Encapsulation
#Property Decorator




# class Book:
#     def __init__(self,value):
#         self.pages=value
#         self.__pages=value

# b1=Book(100)
# print(b1.pages)
# # b1.pages=114
# # print(b1.pages)
# # b1.pages=100
# # print(b1.pages)
# # b1.pages=-99
# # print(b1.pages)


#ENcapsulation
print("Encapsulation")
class Person:
    def __init__(self):
        self.__name=""

    def set_data(self,value):
        self.__name=value
    def get_data(self):
        return self.__name    

p1=Person()
#print(p1.__name)        #Error
p1.set_data("rama")
#print(p1.__name)       #Error
r1=p1.get_data()

print(r1)
print()

#Property function  in Encapsulation
print("Property function  in Encapsulation")
class Person:
    def __init__(self):
        self.__name=""
    def getter(self):
        return self.__name
    def setter(self,value):
        self.__name=value

    getset=property(getter,setter)

p1=Person()
p1.getset="rama"
r1=p1.getset
print(r1)
print()


#Property Decorator
print("Property Decorator")
class Person:
    def __init__(self):
        self.__name=""

    @property
    def dataaccess(self):
        return self.__name

    @dataaccess.setter
    def dataaccess(self,value):
        self.__name=value

p1=Person()
p1.dataaccess="rama"
r1=p1.dataaccess
print(r1)
print()
