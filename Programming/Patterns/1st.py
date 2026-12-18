# print("*")
# print("----------------------------")

# n=int(input("Enter the number: "))
# for i in range(n):
#     print("*",end=" ")
# print("\n=================================")

# n=int(input("Enter the number: "))
# for i in range(n,0,-1):
#     print("*",end=" ")
# print("\n=================================")


# Square 
n=int(input("Enter the number: "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()



#LHS Right Angle triangle
n= int(input("Enter the Num: "))
print("Increment LHS Right Angle triangle")

for i in range(1, n+1):
    for j in range(1,i+1):
        print("*",end="")
    print()

# print(" Decrement LHS Right Angle triangle")
# for i in range(n, 0,-1):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()




n=int(input("Enter the row number: "))
print("RHS Right angle Triangle")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end="")
    print()


