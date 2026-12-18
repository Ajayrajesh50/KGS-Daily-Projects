n=int(input("Enter the Number: "))


def count_digits(n):
    count=0
    while (n>0):
        n=n//10
        count+=1
    return count

def asn(n):
    temp=n
    asn=0
    pow=count_digits(n)
    while n>0:
        base=n%10
        asn=asn+(base**pow)
        n=n//10
    return asn==temp

if asn(n):
    print(n," is an Armstrong Number")
else:
    print(n," is not an Armstrong Number")