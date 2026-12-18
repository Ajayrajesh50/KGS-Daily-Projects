def even(num):
    if(num%2==0):
        return True
    else:
        return False

L=[]
for i in range(0,5):
    num=int(input("Enter the Number: "))
    L.insert(i,num)
# print(L)

# for l in L:
#     if even(l):
#         print(l," is even")
f=list(filter(even,L))
print(f)
print(list(filter(even,L)))
