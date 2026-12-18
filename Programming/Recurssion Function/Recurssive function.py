num=int(input("Enter the Number: "))

#count Digits
# def countDigits(n,count):
#     if(n<=0):
#         return count
#     n=n//10
#     count+=1
#     return countDigits(n,count)

# res=countDigits(num,0)
# print(res)

def countDigits(n):
    count=0
    while n>0:
        n=n//10
        count+=1
    return count

res=countDigits(num)
print(res)


#Factorial
fact=1
def Factorial(num):
    if num==0 or num==1:
        return fact
    return num*(Factorial(num-1))

for i in range(1,11):
    print(Factorial(i))
    