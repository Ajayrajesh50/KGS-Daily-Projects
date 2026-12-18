# Write a Pgm to display the prime No's, count of number of prime No's, cycles taken to display all the factors of a given no.
n=int(input("Enter the Number: "))

#To display check the prime or not
def isPrime(n):
    count=0
    for i in range (1,n+1):
        if n%i==0:
            count+=1
    return count==2

def CountFact(n):
    countfact=0
    countCycles=0
    for i in range(1,n+1):
        countCycles+=1
        if n%i==0:
            countfact=countfact+1
    
    return countfact,countCycles


if isPrime(n):
    print(n," is a Prime Number", end=" ")
else:
     print(n," is not a prime Number",end=" ")


resfact,rescycles=CountFact(n)
print("\nThe no of Factors No  of ",n, "are", resfact)
print("The no of cycles of ",n, "are", rescycles)




#n=int(input("Enter the Number: "))

# def FactCycles(n):
#     cycle=0
#     for i in range(1, (n+1)):
#         cycle+=1
#     print(cycle)

# print("The Number of cycles of the Num is: ")
# FactCycles(n)


#Write a pgm to display to all the factors of each and every No present in the user defined range
#Write a pgm to display to all the  prime numbers present in the user defined range
#Write a pgm to display to all the Non-prime numbers present in the user defined range


    