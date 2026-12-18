class Student:
    school="Telusko"

    @staticmethod
    def info():
        Student.x=1718
        print("Static Method")
        print(Student.x)

Student.info()