def fact1(n):
    print("\n=======================\n")
    print("Decrementing While" )
    fact=1
    while(n>1):
        fact=fact*n
        n-=1
    return fact

def fact2(n):
    print("\n=======================\n")
    print("Incrementing While")
    fact=1
    i=2
    while i<=n:
        fact=i*fact
        i+=1
    return fact

def fact3(n):
    print("\n=======================\n")
    print("Decrementing for")
    fact=1
    for i in range(n,1,-1):
        fact=fact*i
    return fact

def fact4(n):
    fact=1
    for i in range(2,n+1):
        fact=fact*i
    return fact
    

n=int(input("Enter the num: "))



print(fact1(n))
print()
print(fact2(n))
print()
print(fact3(n))
print()
print("\n=======================\n")
print("\n=======================\n")


for i in range(1,n+1):
    print("The factorial of ", i," is", fact4(i))

