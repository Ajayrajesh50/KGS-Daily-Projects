# n=int(input("Enter the n: "))
n=4



# #1. 
print("1. \n")
for i in range(1,n+1):
    for j in range(i,0,-1):
        print(j,end=" ")
    print()
print("===============\n")


# #2. 
print("2. \n")
for i in range(n,0,-1):
    for j in range(i,0,-1):
        print(j,end=" ")
    print()
print("===============\n")


# #2. 
# print("2. Non linear \n")

# for i in range(1,n+1):
#     for j in range(i,(n+i)):
#         print(j,end=" ")
#     print()
    
# print("===============\n")


# print("2.Inverted Non linear \n")

# for i in range(n,0,-1):
#     for j in range((n+i)-1,i-1,-1):
#         print(j,end=" ")
#     print()
    
# print("===============\n")


# print("2. LHS Combinational \n")

# for i in range(n,0,-1):
#     for j in range((n+i)-1,i-1,-1):
#         print(j,end=" ")
#     print()
    
# print("===============\n")





print("22.    \n")
for i in range(1,n+1):
    for j in range(1,(n+1)):
        if(i<j):
            print(j,end=" ")
        else:
            print(i,end=" ")
    print()
print("======================\n") 


print("23.    \n")
for i in range(1,n+1):
    for j in range(1,(n+1)):
        if(i<j):
            print(i,end=" ")
        else:
            print(j,end=" ")
    print()
print("======================\n") 


print("24.    \n")
for i in range(n,0,-1):
    for j in range(n,0,-1):
        if(i<j):
            print(j,end=" ")
        else:
            print(i,end=" ")
    print()
print("======================\n") 


print("25.    \n")
for i in range(n,0,-1):
    for j in range(n,0,-1):
        if(i<j):
            print(i,end=" ")
        else:
            print(j,end=" ")
    print()
print("======================\n") 









print("\n\n\n\n")



print("Number Continuations")
print("26.    \n")
count=1
for i in range(1,n+1):
    for j in range(1,n+1):
        print(count,end=" ")
        count+=1
    print()
print("======================\n") 


print("27.    \n")
count1=1

for i in range(1,n+1):
    count2=n*i
    for j in range(1,n+1):
        if (i%2!=0):
            print(count1,end=" ")
        else:
            print(count2,end=" ")
            count2-=1
        count1+=1
    print()
print("=========================\n")

print("28. \n")
for i in range(1,n+1):
    for j in range(1,i+1):
        if(i+j)%2==0:
            print("1",end=" ")
        else:
            print("0",end=" ")
    print()
print("=========================\n")


print("29. \n")
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i%2==0):
            print("1",end=" ")
        else:
            print("0",end=" ")
    print()
print("=========================\n")



print("30. \n")
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print("0",end=" ")
        else:
            print("1",end=" ")
    print()
print("=========================\n")

