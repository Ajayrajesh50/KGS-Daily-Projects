n=4

#1. LHS 
print("2. LHS\n")
noc=n
for i in range(1,n*2):
    for j in range(noc,n+1):
        print(chr(64+j),end=" ")
    print()
    if i<n:
        noc-=1
    else:
        noc+=1
print("=====================\n")

