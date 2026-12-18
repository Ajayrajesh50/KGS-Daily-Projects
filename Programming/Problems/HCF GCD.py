n1=int(input("Enter the NUmber1: "))
n2=int(input("Enter the NUmber2: "))

# def HCF(n1,n2):
#     if(n1<n2):
#         min=n1
#     else:
#         min=n2

#     hcf=1
#     for i in range(1,min+1):
#         if(n1%i==0 and n2%i==0):
#             hcf=i
#     return hcf

# res=(HCF(n1,n2))
# print("The HCF is: ",res)
# print()

def co_prime(n1,n2):
    if(n1<n2):
        min=n1
    else:
        min=n2

    hcf=1
    for i in range(1,min+1):
        if(n1%i==0 and n2%i==0):
            hcf=i
    return hcf

if co_prime(n1,n2)==1:
    print(n1," and ", n2," are co-prime Numbers")
else:
    print(n1," and ", n2," are not co-prime Numbers")


