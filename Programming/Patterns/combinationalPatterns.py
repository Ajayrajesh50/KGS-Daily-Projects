# #1. Combinational LHS Right Ange Triangle
# print("1. Combinational LHS Right Ange Triangle")
# n=int(input("Enter n: "))
# noc=1
# for i in range(1,n*2):
#     for j in range(1,(noc+1)):
#         print("*",end=" ")
#     print()

#     if(i<n):
#         noc+=1
#     else:
#         noc-=1
# print("===================================\n")



# #2. Combinational RHS Right Ange Triangle
# print("2. Combinational RHS Right Ange Triangle")
# n=int(input("Enter n: "))
# noc=1

# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#         print(" ",end=" ")
#     #2. Combinational RHS Right Ange Triangle
#     for j in range(1,(noc+1)):
#         print("*",end=" ")
#     print()

#     if(i<n):
#         noc+=1
#     else:
#         noc-=1
# print("========================\n")


# #3. Diamond
# print("3. Diamond")
# n=int(input("Enter the N: "))

# noc=1
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#         print(" " ,end="")
#     #3. Diamond
#     for j in range(1,noc+1):
#         print("*",end=" ")
#     print()
#     if i<n:
#         noc+=1
#     else:
#         noc-=1
# print("============================\n")



# #4. Special Diamond
# print(" special Diamond")
# n=int(input("Enter the N: "))

# noc=1
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#         print(" " ,end="")
#     #4. Special Diamond
#     for j in range(1,noc*2):
#         print("*",end="")
#     print()
#     if i<n:
#         noc+=1
#     else:
#         noc-=1
# print("===================================\n")


#5. K
# print("K Pattern ")
# n=int(input("ENter n: "))
# noc=n
# for i in range(1,n*2):

#     for j in range(1,noc+1):
#         print("*",end="")
#     print()
#     if(i<n):
#         noc-=1
#     else:
#         noc+=1
# print("========================\n")




#6.Inverted K
# print("Inverted K")
# n=int(input("ENter n: "))
# noc=n
# for i in range(1,n*2):
#     for k in range(1,n-noc+1):
#         print(" ",end="")
#     for j in range(1,noc+1):
#         print("*",end="")
#     print()
#     if(i<n):
#         noc-=1
#     else:
#         noc+=1
# print("========================\n")

# #7. Sand Clock
print("sand Clock Pattern")
n=int(input("ENter n: "))
noc=n
for i in range(1,n*2):
    for k in range(1,n-noc+1):
        print(" ",end="")
    for j in range(noc*2,0,-1):
        print("*",end="")
    print()
    if(i<n):
        noc-=1
    else:
        noc+=1
print("========================\n")



