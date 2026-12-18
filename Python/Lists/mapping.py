def Operation(num):
    r=num+10
    return r
L=[]
i=0
while i<=4:
    n=int(input("Enter a value: "))
    L.insert(i,n)
    i+=1
print(L)        #[10,20,30,40,50]

k=list(map(Operation,L))
print(k)        #[20,30,40,50,60]

print("\nUsing Lambda Function")
k=list(map(lambda num:num%2==0,L))
print(k)        #[20,30,40,50,60]