# calling the function by a variable
#assigning the memory address of the function to the variable 
#then call the func by that variable

def func1():
    print("fun1 is invoked")

def disp(a,b):
    c=a*b
    print(c)

print(func1)        #prints memory address
print(disp)         #prints memory address

ptr1=func1
print(ptr1)         #prints memory address
ptr2=disp
print(ptr2)         #prints memory address

ptr1()          #call the func1() 
ptr2(10,50)     #call the disp()