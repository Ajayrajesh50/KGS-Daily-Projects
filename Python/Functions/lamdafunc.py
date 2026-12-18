#Normal Function
#lambdaFunction 
#Lambda with Filter


#Normal Function
# def square(n):
#     n=n*n
#     print(n)
#     print()
# square(6)


#lambdaFunction 
# k=lambda a:a*a
# print(k(5))
# print()

# for i in range(1,11):
#     print(k(i))
# print()

# k=lambda a,b:a+b
# print(k(5,30))
# print()




#Lambda with Filter to find the even Numbers

L=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
# for i in range(1,6):
#     n=int(input("Enter the n: "))
#     L.insert(i,n)
print(L)

F=lambda num : num%2==0


k=list(filter(lambda num:num%2==0,L))
print(k)
k=list(filter(F,L))
print(k)
