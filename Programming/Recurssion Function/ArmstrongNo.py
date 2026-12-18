# # count Digits
# def countDigits(n,count):
#     if(n<=0):
#         return count
#     n=n//10
#     count+=1
#     return countDigits(n,count)



# def isAsn(n,pow,asn,temp):
    
#     if(n<=0):
#         return temp==asn
#     base=n%10
#     asn=asn+(base**pow)
#     n=n//10
#     return isAsn(n,pow,asn,temp)


# # n=int(input("Enter a number: "))

# for i in range(1,1001):
#     pow=countDigits(i,0)
#     if isAsn(i,pow,0,i):
#         print(i)
# # else:
# #     print("Not an Asn")



#Using Loops
def countDigits(n):
    count=0
    while n>0:
        n=n//10
        count+=1
    return count

n=int(input("Enter a number: "))
