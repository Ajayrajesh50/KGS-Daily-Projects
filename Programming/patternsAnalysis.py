n=int(input("Enter the n: "))

# 1. LHS right angle triangle
print("1. LHS right angle triangle \n")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end=" ")
    print()
print("====================\n")
# # 1.LHS right angle triangle
print("1. LHS right angle triangle \n")
for i in range(n,0,-1):
    for j in range(n,i-1,-1):
        print(i,end=" ")
    print()
print("====================\n")


# 2. LHS right angle triangle
print("2. LHS right angle triangle \n")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(i,end=" ")
    print()
print("====================\n")

# 2.LHS right angle triangle
print("2. LHS right angle triangle \n")
for i in range(1,n+1):
    for j in range(n,i-1,-1):
        print(i,end=" ")
    print()
print("====================\n")


print("3. RHS right angle triangle \n")
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print("====================\n")

print("4. Inverted RHS right angle triangle \n")
for i in range(n,0,-1):
    for k in range(n,i,-1):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(i,end=" ")
    print()
print("====================\n")
