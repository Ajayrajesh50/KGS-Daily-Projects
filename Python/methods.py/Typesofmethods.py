class Student:
    school="Telusko"

    def __init__(self,m1,m2,m3):        #Instance method
        self.m1=m1
        self.m2=m2
        self.m3=m3

    def avg(self):          #Instance method
        return (self.m1 + self.m2 + self.m3)/3

    @classmethod
    def info(cls):
        print(cls.school)



s1=Student(80,90,90)
s2=Student(100,90,100)

print(s1.school)        #can be calling class variable using method also
print(Student.school)   #calling class variable using class name
print()

print(s1.avg())     #Calling Instance methods using objects
print(s2.avg())
print()

Student.info()