 #1. ButterFly Pattern
print("Butterfly Pattern")
n= int(input("Enter n: "))
noc=1
nor=(n*2)-1
for i in range(1,(n*2)):
    for j in range(1,(n*2)):
        if(j<=noc or j>=nor):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

    if i<n:
        noc+=1
        nor-=1
    else:
        noc-=1
        nor+=1
print("===========================\n")

# 2.#Hallowon Pattern
print("Hallowon Pattern")

#n=int(input("Enter n: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("===========================\n")



3.#Hallowon with Slant lines Pattern
print("Hallowon with diagonal lines Pattern")

#n=int(input("Enter n: "))
def midstar(n):
    if n%2==0:     #only for mis star and n is even
        n=n+1

    for i in range(1,n+1):
        for j in range(1,n+1):
            if(i==1 or i==n or j==1 or j==n or i==j or i+j==n+1):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
midstar(n)
print("===========================\n")


# for i in range(1,11):
#     midstar(i)
#     print(i," mid star")
#     print("================================\n")



#4. Hallowan Sand clock
print("Hallowan Sand clock")
#n= int(input("enter n: "))
if n%2==0:
    n=n+1

for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or i==j or i+j==n+1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("==========================\n")



#5. Hallowan Butterfly
print("Hallowan Butterfly")
#n= int(input("enter n: "))
if n%2==0:
    n=n+1

for i in range(1,n+1):
    for j in range(1,n+1):
        if(j==1 or j==n or i==j or i+j==n+1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("==========================\n")





#6.Hallow lHS Right angle Triangle
print("Hallow lHS Right angle Triangle")
#n= int(input("Enter n: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if(j==1 or i==n or i==j ):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("==========================\n")



#7.Hallow Inverted LHS Right angle Triangle
print("Hallow Inverted LHS Right angle Triangle")
#n= int(input("Enter n: "))
for i in range(n,0,-1):
    for j in range(1,n+1):
        if(j==1 or i==n or i==j ):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("================================\n")


#8.Hallow RHS Right angle Triangle
print("Hallow RHS Right angle Triangle")
#n= int(input("Enter n: "))
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        if(j==1 or i==n or i==j):
            print("*",end="")
        else:
            print(" ",end="")
    print()
print("================================\n")


#8.Hallow Pyramid Triangle Pattern
print("Hallow Pyramid Triangle Pattern")
# n= int(input("Enter n: "))
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        if(j==1 or i==n or i==j):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("================================\n")



#9. Inverted LHS Right Angle Triangle
print("9.Inverted LHS Right Angle Triangle")
# n= int(input("Enter n: "))

for i in range(1,n+1):

    for k in range(1,i,-1):
        print(" ",end="")
    for j in range(1,n+1):
        if(i==1 or j==1 or i+j==n+1):
        
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("================================\n")

#9. Inverted LHS Right Angle Triangle
print("9.Inverted LHS Right Angle Triangle")
# n= int(input("Enter n: "))

for i in range(n,0,-1):
    for k in range(1,i,-1):
        print(" ",end="")
    for j in range(1,n+1):
      
        if(i==n or j==1 or i==j):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("================================\n")


#10. Inverted RHS  Right angle
print("10. Inverted RHS  Right angle\n")

for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or j==n or i==j):
            print("*",end="")
        else:
            print(" ",end="")
    print()


#10. Hallow Inverted Pyramid
print("10. Hallow Inverted Pyramid\n")

for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or j==n or i==j):
            print("* ",end="")
        else:
            print(" ",end="")
    print()