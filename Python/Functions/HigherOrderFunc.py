def func1():
    print("Func in Invoked")
def func2(a,b):
    c=a+b
    print(c)

def disp(ptr1,ptr2):
    ptr1()
    ptr2(10,20)

print(func1)
ptr3=func1                             
print(func2)
ptr4=func2  

ptr3()          #calls func1()
ptr4(100,200)   #calls func2()
disp(ptr3,ptr4)   
