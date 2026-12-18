n=4

#1. Square
print("1.Square\n")
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()
print("=====================\n")

#2. LHS 
print("2. LHS\n")
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("=====================\n")

#3. InvertedLHS 
print("3. Inverted LHS\n")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("=====================\n")



#4. RHS 
print("4. RHS\n")
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end=" ")
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("=====================\n")



#5. Inverted RHS 
print("5. Inverted RHS\n")
for i in range(n,0,-1):
    for k in range(n,i,-1):
            print(" ",end=" ")
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("=====================\n")


#6. Pyramid
print("6. Pyramid\n")
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("=====================\n")


#7. Inverted Pyramid
print("7. Inverted Pyramid\n")
for i in range(n,0,-1):
    for k in range(n,i,-1):
            print(" ",end="")
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print("=====================\n")



#8. Special Pyramid 
print("8. Special Pyramid\n")
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i*2):
        print("*",end="")
    print()
print("=====================\n")



#9. Inverted Special Pyramid
print("9. Inverted Special Pyramid\n")
for i in range(n,0,-1):
    for k in range(n,i,-1):
            print(" ",end="")
    for j in range(1,i*2):
        print("*",end="")
    print()
print("=====================\n")



#10. RHS Parallelogram
print("10. RHS Parallelogram \n")
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end=" ")
    for j in range(1,n+1):
        print("*",end=" ")
    print()
print("=====================\n")



#11. Inverted RHS Parallelogram
print("11.Inverted RHS Parallelogram \n")
for i in range(n,0,-1):
    for k in range(n,i,-1):
        print(" ",end=" ")
    for j in range(1,n+1):
        print("*",end=" ")
    print()
print("=====================\n")


