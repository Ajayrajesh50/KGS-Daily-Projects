 # 1. Print numbers: Write a program to print numbers from 1 to 20.
# 2. Even or Odd: Check whether a given number is even or odd.
# 3. Sum of numbers: Find the sum of all numbers from 1 to N.
# 4. Multiplication table: Print the multiplication table of a given number.
# 5. Count digits: Count the total number of digits in a given number.


 # 1. Print numbers: Write a program to print numbers from 1 to 20.
# n=int(input("Enter the n: "))
# for i in range (1,n+1):
#     print(i,end=" ")

# 2. Even or Odd: Check whether a given number is even or odd.

# num=int(input("Enter the  Number: "))
# def even(n):
#     count=0
#     for i in range(1,n+1):
#         if(i%2==0):
#             print(i,end=" ")
#             count+=1
#     print("\nThe Count is: ",count)

# def odd(n):
#     count=0
#     for i in range(1,n+1):
#         if(i%2!=0):
#             print(i,end=" ")
#             count+=1
#     print("\nThe Count is: ",count)

# print("The Even Numbers are: ")
# if even(num):
#     print(num,end=" ")

# print("\nThe odd Numbers are: ")
# if odd(num):
#     print(num,end=" ")


# 3. Sum of numbers: Find the sum of all numbers from 1 to N.

# def sum(n):
#     sum=0
#     for i in range(1,n+1):
#         sum+=i
#         print(sum)

# num=int(input("Enter the  Number: "))
# sum(10)


# 4. Multiplication table: Print the multiplication table of a given number.
# def tables(n):
#     for i in range (1,11):
#         print(n ," * ",i," = ",n*i)
#     print()

# num=int(input("Enter the  Number: "))
# for i in range (1,num+1):
#     tables(i)


# 5. Count digits: Count the total number of digits in a given number.

def count_digits(n):
    count=0
    while(n>0):
        n=n//10
        count+=1
    print(count)

num=int(input("Enter the  Number: "))
count_digits(num)
