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
    temp=temp*-1
    return asn==temp

n=int(input("n: "))
for i in range (1,n+1):
    if(isAsn(i)):
        print(i)