

def countDigits(n):
    count=0
    while (n>0):
        n=n//10
        count+=1
    return count

def isAsn(n):
    temp=n            #To compare the original value equal to asn
    if n<0:
        n=n*-1        #To check for '-'ve Asn's

    pow=countDigits(n)
    asn=0
    while(n>0):
        base=n%10
        asn=asn+(base**pow)
        n=n//10
    # temp=temp*-1
    return asn==temp

#To check a positive Number
#To check a negative Number n and temp is Multiply by -1

# n= int(input("Enter a Number: "))
# for i in range(1,n+1):
#     if isAsn(i):
#         print(i," is an ArmStrong Number")

# for i in range(1,n+1):
#     if not isAsn(i):
#         print(i," is  not an ArmStrong Number")


# n= int(input("Enter a Number: "))
# Arm=[]
# NonArm=[]
# for i in range (1,n+1):
#     if isAsn(i):
#         Arm.append(i)
#     else:
#         NonArm.append(i)


#To print the first n Armstrong Numbers
n= int(input("Enter the Number: "))

asn_count=0
i=1
while(asn_count<n):
    if isAsn(i):
        print(i," is Asn No.")
        asn_count+=1
    i+=1