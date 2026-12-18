def fib_series1(pos):
    n1,n2=0,1
    while(pos>0):
        print(n1,end=" ")
        temp=n1 + n2
        n1=n2
        n2=temp
        pos-=1

def fib_series2(pos):
    i=1
    n1,n2=0,1
    while(i<=pos):
        print(n1,end=" ")
        temp=n1+n2
        n1=n2
        n2=temp
        i+=1

def fib_series3(pos):
    n1,n2=0,1
    for i in range(pos,0,-1):
        print(n1,end=" ")
        res=n1+n2
        n1=n2
        n2=res

def fib_series4(pos):
    n1,n2=0,1
    for i in range(1,pos+1):
        print(n1, end=" ")
        res=n1+n2
        n1=n2
        n2=res


pos=int(input("Enter the num: "))


fib_series1(pos)
print()
fib_series2(pos)
print()
fib_series3(pos)
print("\n=====================\n")



num=int(input("Enter the num to find fib: "))
fib_series4(num)
print()