a= int(input("Enter the value of a: "))
b= int(input("Enter the value of b: "))
c= int(input("Enter the value of c: "))

if(a>b):
    if(a>c):
        print("a is Greater.")
    else:
        print("c is Greater")

elif(b>a):
    print("b is greater.")

else:
    print("a and b are both")
