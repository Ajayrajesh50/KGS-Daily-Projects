n=int(input("Enter the n: "))

#Incrementing While
def Increment_while(n):
    i=1
    fact=1
    print("Increment_while(n)")
    while(i<=n):
        fact=fact*i
        i+=1
    print(fact)
    print("\n")

#Decrementing While
def Decrement_while(n):
    fact=1
    print("DEcrement_while(n)")
    while(n>0):
        fact=fact*n
        n-=1
    print(fact)
    print("\n")

#Incrementing for
def Increment_for(n):
    fact=1
    print("Increment_for")
    for i in range(1,n+1):
        fact=fact*i
        
    print(fact)
    print("\n")

#Decrementing for
def Decrement_for(n):
    fact=1
    print("Decrement_for ")
    for i in range(n,0,-1):
        fact=fact*i
    print(fact)
    print("\n")


Increment_while(n)
Decrement_while(n)
Increment_for(n)
Decrement_for(n)