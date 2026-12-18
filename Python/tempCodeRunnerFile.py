class Student:
    school="Telusko"

    def __init__(self,m1,m2,m3):
        self.m1=m1
        self.m2=m2
        self.m3=m3

    def avg(self):
        return (self.m1 + self.m2 + self.m3)/3



s1=Student(80,90,90)
s2=Student(100,90,100)

print(s1.school)
print(s2.school)
print(Student.school)
print()

print(s1.avg())
print(s2.avg())