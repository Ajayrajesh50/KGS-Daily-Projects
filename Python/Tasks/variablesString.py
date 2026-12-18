#1.  Student
print("1. Student Data")
class Student:
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course

    def display(self):
        print("\nName:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)
        print()


s1=Student("Ajay",22,"Java")
s2=Student("Prajwal",21,"Python")

s1.display()
s2.display()
print("======================================\n")




#2.
class Employee:
    company="KGS"

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Company:",self.company)
        #print("Company:",Employee.company)
        print()


s1=Employee("Ajay",40000)
s2=Employee("Prajwal",50000)

s1.display()
s2.display()
print("======================================\n")



 #3. 
class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def add(self,a,b):
        return a + b
        
    def subtract(self,a,b):
        return a-b

    @staticmethod
    def multiply(a,b):
        return a*b
    
    @staticmethod
    def divide(a,b):
        if(a<b):
            print("a must be Greater than b")
        else:
            return a//b

        

a=int(input("Enter a:"))
b=int(input("Enter b:"))

c1=Calculator(a,b)
print(c1.add(a,b))
print(c1.subtract(a,b))
print(Calculator.multiply(a,b))
print(Calculator.divide(a,b))
print()
print(c1.multiply(a,b))
print(c1.divide(a,b))
print("======================================\n")




#4. String
str=input("Enter the String: ")

print("Length: ",len(str))
print("First character: ",str[0])
print("Last character: ",str[-1])

#lowercase to Uppercase
i=0
new_str=""
while(i<=len(str)-1):
    data=str[i]
    ascii=ord(data)

    if(ascii >=97 and ascii<=122 ):
        new_ascii=ascii-32
        char_conv=chr(new_ascii)
        new_str=new_str+char_conv
    else:
        new_str=new_str+data
    i+=1
print("Uppercase: ",new_str)

#uppercase to lowercase
i=0
new_str=""
while(i<=len(str)-1):
    data=str[i]
    ascii=ord(data)

    if(ascii>=65 and ascii<=90):
        new_ascii=ascii+32
        char_conv=chr(new_ascii)
        new_str=new_str+char_conv
    else:
        new_str=new_str+data
    i+=1

print("Lowercase: ",new_str)




#Count of char
chr=input("Enter a char to count: ")

count=0
i=0
while i<=len(str)-1:
    if(str[i]==chr):
        count+=1
    i+=1
print("Count of ",chr,": ",count)


#reverse a string

print("Reverse: ",str[::-1])
print("======================================\n")





#5. Bank Account
class BankAccount:
    bank_name="KGS Bank"
    total_accounts=0

    def __init__(self,account_holder,Balance):
        self.account_holder=account_holder
        self.Balance=Balance
        BankAccount.total_accounts+=1


    def deposit(self,amount):
        if amount>0:
            self.Balance+=amount
            print("Deposited: ",amount)
        else:
            print("Deposit amount must be greater than zero.")

    def withdraw(self,amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.Balance:
            print("Insufficient Balance.")
        else:
            self.Balance -= amount
            print("Withdrawn:", amount)

    def display(self):
        print("Account holder:", self.account_holder)
        print("Bank:", BankAccount.bank_name)
        print("Balance:", self.Balance)



a1=BankAccount("Ajay",10000)
a2=BankAccount("prajwal",12000)
a3=BankAccount("Baba",15000)

a1.deposit(10000)
a1.withdraw(5000)
a1.display()
print()

a2.deposit(12000)
a2.withdraw(7000)
a2.display()
print()

a3.deposit(20000)
a3.withdraw(12000)
a3.display()
