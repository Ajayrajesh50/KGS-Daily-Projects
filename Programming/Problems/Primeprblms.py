#Write a pgm to display to all the factors of each and every No present in the user defined range
#Write a pgm to display to all the  prime numbers present in the user defined range
#Write a pgm to display to all the Non-prime numbers present in the user defined range




#Write a pgm to display to all the factors of each and every No present in the user defined range

# start=int(input("Enter the start number: "))
# end=int(input("Enter the end number: "))

# def factors(n):
#     print("The Factors of",n, " are: ",end=" ")
#     for i in range (start,end+1):
#         if n%i==0:
#             print(i,end=" ")
#     print()
            
# if(start>end):
#     print("Invalid Input")
# else:
#     for i in range(start,end+1):
#         factors(i)


#Write a pgm to display to all the  prime numbers present in the user defined range

# start=int(input("Enter the Start Number: "))
# end=int(input("Enter the End Number: "))

# def is_prime(n):
#     count=0
#     for i in range(1,n+1):
#         if(n%i==0):
#             count+=1
        
#     return count==2

# if(start>end):
#     print("The start No should be smaller that the End")
# else:
#     print("\nThe Prime Number from ",start," to", end, " are: ")
#     count=0
#     for i in range(start,end+1):
#         if is_prime(i):
#             print(i, end=" ")
#             count+=1
#     print("\nThe No of Prime Numbers with in ",end," is: ",count)
            
    
#     print("\n")

#     print("The non-Prime Number from ",start," to", end, " are: ")
#     count=0
#     for i in range(start,end+1):
#         if not is_prime(i):
#             print(i, end=" ")
#             count+=1
#     print("\nThe No of non-Prime Numbers with in ",end," is: ",count)
#     print()
#print("=======================================================================")





# def is_prime(n):
#     count=0
#     for i in range(1,n+1):
#         if(n%i==0):
#             count+=1
        
#     return count==2

# def is_count__2(n):
#     count=0
#     for i in range(1,n+1):
#         if(n%i==0):
#             print(n)
#             count+=1

# num=int(input("Enter the Number: "))
# res=is_prime(num)
# # i=2
# # while(i<=num):
# #         for i in range(2, res):
# #             if(is_prime(i)):
# #                 print(i,end=" ")
# #                 i+=1




# start=int(input("Enter the start number: "))
# end=int(input("Enter the end number: "))

# def factors(n):
#     print("The Factors of",n, " are: ",end=" ")
#     for i in range (start,end+1):
#         if n%i==0:
#             print(i,end=" ")
#     print()
            
# if(start>end):
#     print("Invalid Input")
# else:
#     for i in range(start,end+1):
#         factors(i)


#Write a pgm to display to all the  prime numbers present in the user defined range



# 4.	WAP to display first n prime Num’s
def is_prime(n):
    count=0
    i=1
    while(i<n+1):
        if(n%i==0):
            count+=1
        i+=1
    return count==2

num=int(input("Enter the Number: "))

prime_count=0
i=2
print("The First ",num," non-prime Numbers are: ")
while(prime_count<num):
    if (is_prime(i)):
        print(i,end=" ")
        prime_count+=1
    i+=1

 
print("\n\n====================================\n")




# 5.	WAP to display first n non-prime Num’s
def is_prime(n):
    count=0
    i=1
    while(i<=n):
        if(n%i==0):
            count+=1
        i+=1
    return count==2

num= int(input("Enter the Number: "))
prime_count=0
i=2
count=0
print("The First ",num," non-prime Numbers are: ")
while(prime_count<num):
    if not (is_prime(i)):
        print(i,end=" ")
        prime_count+=1
        count+=1
    i+=1
print()
print("The No of prime's are: ",count)




    
        
