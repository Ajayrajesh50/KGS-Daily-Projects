# 1.	WAP to display the count of no of factors using the square root logic
# 2.	WAP to check whether the given num is prime or not
# 3.	WAP to display all the Prime number present in the user defined range
# 4.	WAP to display first n prime Num’s
# 5.	WAP to display first n non-prime Num’s



#1.	WAP to display the count of no of factors using the square root logic
num=int(input("Enter the NUmber: "))
def CountFact(n):
    count=0
    i=1
    while(i*i<=n):
        if(n%i==0):
            print(i,end=" ")
            count+=1
            if(i!=n//i):
                print(n//i,end=" ")
                count+=1
        i+=1
    print("\nThe no of Factors of ",n," is: ",end="")
    return count
print(CountFact(num))
print("======================================================")




# 2.	WAP to check whether the given num is prime or not
# 3.	WAP to display all the Prime number present in the user defined range
start= int(input("Enter the start Number: "))
end= int(input("Enter the end Number: "))

def is_prime(n):
        count=0
        i=1
        while(i*i<=n):
            if(n%i==0):
                count+=1

                if(i!=n//i):
                    count+=1
            i+=1
        return count==2
        
if (start<end):
    print("\nThe Prime Numbers from ",start, " to ",end," are: ")
    count_prime=0
    for i in range(start,end+1):
        if is_prime(i):
            print(i,end=" ")
            count_prime+=1
    print("\nThe No of Prime Num are: ",count_prime)
    print()

    print("\nThe Non-Prime Numbers from ",start, " to ",end," are: ")
    count_prime=0
    for i in range(start,end+1):
        if not is_prime(i):
            print(i,end=" ")
            count_prime+=1
    print("\nThe No of Prime Num are: ",count_prime)
    print()
else:
    print("Invalid Input")

                