#WAP to insert a only 5 Integer value store it in a list

L=[]
i=0
while i<=4:
    n=int(input("Enter the Number: "))
    L.insert(i,n)
    i+=1
print(L)

# for l in L:
#     print(l)

i=0
while i<=4:
    data=L[i]
    print(data)
    i+=1