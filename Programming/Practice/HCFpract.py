n1=int(input("Enter the n1: "))
n2=int(input("Enter the n2: "))

def HCF(n1,n2):
    if(n1<n2):
        min=n1
    else:
        min=n2

    hcf=1
    for i in range(1,min+1):
        if(n1%i==0 and n2%i==0):
            hcf=i
    print(hcf)

HCF(n1,n2)