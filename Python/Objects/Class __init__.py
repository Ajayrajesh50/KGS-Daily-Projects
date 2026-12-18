class Student:

    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place

s1=Student("sita",22,"Nepal")
s2=Student("Rama",23,"Ayodhya")
s3=Student("Lakshmana",21,"Ayodhya")
s4=Student("Hanumantha",25,"Kiskindhe")

print(s2.name,s3.name)
print(s2.place)
print(f"{s4.name} ({s4.age})")
print(s4.place)







