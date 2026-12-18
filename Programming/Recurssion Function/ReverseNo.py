n=int(input("ENter a num: "))

def reverseNum(n,rev):
    if n<=0:
        return rev

    rem=n%10
    rev=(rev*10)+rem
    n=n//10
    return reverseNum(n,rev)

print(reverseNum(n,0))