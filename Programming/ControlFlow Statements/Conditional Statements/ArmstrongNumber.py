# n= int(input("Enter a Number: "))

def countDigits(n):
    count=0
    while(n>0):
        n= n//10
        count= count+1
        
    return count


def isAsn(n):
    
        temp=n
        asn=0
        pow= countDigits(n)
    
        while (n>0):
            base=n%10
            asn=asn+(base**pow)
            n=n//10
            
        return temp==asn

start= int(input("Enter the start number: "))
end= int(input("Enter the end  number: "))
if (start>end):
    print("Invalid Input")
else:
     print("  ArmStrong Numbers")
     for i in range (start,end+1):
        if isAsn(i):
            print(i,end=" ")

     print("\n non   ArmStrong Numbers")
     for i in range (start,end+1):
    
        if not isAsn(i):
            print(i,end=" ")
        

