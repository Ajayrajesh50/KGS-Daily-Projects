n= int(input("Enter the n: "))
print()

#1. Square
print("1.Square\n")
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()

    
print("==========================\n")
print("Triangles\n")

#2. LHS Right Angle Triangle
print("2.LHS Right Angle Triangle \n")

for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("==========================\n")




#3. LHS Inverted Right Angle Triangle
print("3.LHS Inverted Right Angle Triangle\n")

for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("===========================\n")




#4. RHS Right Angle Triangle
print("4. RHS Right Angle Triangle \n")

for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end="")
    print()
print("===========================\n")




#5. RHS Inverted Right Angle Triangle
print("5. RHS Inverted Right Angle Triangle \n")

for i in range(n,0,-1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end="")
    print()
print("===========================\n")



#6.Pyramid
print("6.Pyramid \n")

for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("===========================\n")

#7.Inverted Pyramid
print("7. Inverted Pyramid \n")

for i in range(n,0,-1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("===========================\n")


#8.special Pyramid
print("8.Special Pyramid \n")

for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i*2):
        print("*",end="")
    print()
print("===========================\n")

#9. Inverted special Pyramid
print("9. Inverted Special Pyramid \n")

for i in range(n,0,-1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i*2):
        print("*",end="")
    print()
print("===========================\n")


#10.RHS Paralelloram
print("10. RHS Paralelloram\n")

for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,n+1):
        print("*",end=" ")
    print()


#11.RHS Paralelloram
print("11. RHS Paralelloram\n")

for i in range(n,0,-1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,n+1):
        print("*",end=" ")
    print()

