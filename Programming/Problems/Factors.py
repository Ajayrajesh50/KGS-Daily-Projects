# print and count the no of Factors of a number

# n= int(input("Enter The number: "))
# def dis_factors(n):
#     for i in range(1,n+1):
#         if n%i==0:
#             print(i,end=", ")

# #count the no of factors
# def count_fact(n):
#     count=0
#     for i in range(1, n+1):
#         if (n%i==0):
#             count+=1
#     print()
#     return count

# dis_factors(n)         
# print(count_fact(n))
# print("\n==========================\n")

# print and count the no of Factors of a number in user defined range
# def disp_fact(n):
#     count=0
#     print("The Factors of ",n," are: ",end=" ")
#     for i in range(1,n+1):
#         if(n%i==0): 
#             print(i,end=" ") 
#             count+=1
#     print()
#     print("The No of Factors is: ",count)
#     print()

# start=int(input("Enter the start Number: "))
# end=int(input("Enter the end Number: "))

# for i in range(start,end+1):
#     (disp_fact(i))
#     print("\n======================\n")



#Factorial of a Number

def fact(n):
    if(n==1 or n==0):
        return 1
    else:
        return (n)*fact(n-1)
num=int(input("Enter the Number: "))

for i in range(1,num+1):
    print(fact(i))