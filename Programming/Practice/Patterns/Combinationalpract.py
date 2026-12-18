n=int(input("Enter n: "))
print()

#1. LHS and Inverted LHS
print("1. LHS and Inverted LHS\n")
noc=1
for i in range(1,n*2):
    for j in range(1,noc+1):
        print("*",end=" ")
    print()
    if i<n:
        noc+=1
    else:
        noc-=1
print("======================\n")



#2. RHS and Inverted RHS
print("2. RHS and Inverted RHS\n")
noc=1
for i in range(1,n*2):
    for k in range(n,noc,-1):
        print(" ",end="")
    for j in range(1,noc+1):
        print("*",end="")
    print()
    if i<n:
        noc+=1
    else:
        noc-=1
print("======================\n")


#3. Diamond Pattern
print("3. Diamond Pattern\n")
noc=1
for i in range(1,n*2):
    for k in range(n,noc,-1):
        print(" ",end="")
    for j in range(1,noc+1):
        print("*",end=" ")
    print()
    if i<n:
        noc+=1
    else:
        noc-=1
print("======================\n")


#4.Special Diamond Pattern
print("4. Special Diamond Pattern\n")
noc=1
for i in range(1,n*2):
    for k in range(n,noc,-1):
        print(" ",end="")
    for j in range(1,noc*2):
        print("*",end="")
    print()
    if i<n:
        noc+=1
    else:
        noc-=1
print("======================\n")


#5.K Pattern
print("5. K Pattern\n")
noc=n
for i in range(1,n*2):
    for j in range(1,noc+1):
        print("*",end="")
    print()
    if i<n:
        noc-=1
    else:
        noc+=1


#6. Inverted K Pattern
print("6. Inverted K Pattern")
noc=n
for i in range(1,n*2):
    for k in range(1,n-noc+1):
        print("-",end="")
    for j in range(1,noc+1):
        print("*",end="")
    print()
    if i<n:
        noc-=1
    else:
        noc+=1
print("==========================\n")



# 7. Sand Clock Pattern
print(" 7. Sand clock  Pattern")
noc=n
for i in range(1,n*2):
    for k in range(1,n-noc+1):
        print(" ",end="")
    for j in range(noc*2-1,0,-1):
        print("*",end="")
    print()
    if i<n:
        noc-=1
    else:
        noc+=1
print("==========================\n")


