# WAP to display 4 to 1 in decrementing order without using loops and no code redundancy

n=int(input("ENter a number: "))

# def dispNum4(n):
#     print(n)
#     dispNum3(n-1)

# def dispNum3(n):
#     print(n)
#     dispNum2(n-1)

# def dispNum2(n):
#     print(n)
#     dispNum1(n-1)

# def dispNum1(n):
#     print(n)

# dispNum4(n)
#print("==========================\n")




#
def dispNum(n):
    if n<=0:
        return 0
    print(n)
    dispNum(n-1)
dispNum(n)