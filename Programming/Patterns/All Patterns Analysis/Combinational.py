n=4


# #1. LHS 
# print("2. LHS\n")
# noc=1
# for i in range(1,n*2):
#     for j in range(1,noc+1):
#         print("*",end=" ")
#     print()
#     if i<n:
#         noc+=1
#     else:
#         noc-=1
# print("=====================\n")


# #2. RHS 
# print("2. RHS\n")
# noc=1
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#             print(" ",end=" ")
#     for j in range(1,noc+1):
#         print("*",end=" ")
#     print()
#     if i<n:
#         noc+=1
#     else:
#         noc-=1
# print("=====================\n")

# #3. Diamond
# print("3. Diamond\n")
# noc=1
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#             print(" ",end="")
#     for j in range(1,noc+1):
#         print("* ",end="")
#     print()
#     if i<n:
#         noc+=1
#     else:
#         noc-=1 
# print("=====================\n")


# #4. Special  Diamond
# print("4. Special Diamond\n")
# noc=1
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#             print(" ",end="")
#     for j in range(1,noc*2):
#         print("*",end="")
#     print()
#     if i<n:
#         noc+=1
#     else:
#         noc-=1 
# print("=====================\n")


# # 5. K Pattern
# print("5. K Pattern \n")
# noc=n
# for i in range(1,n*2):
#     # for k in range(n,noc,-1):
#     #         print(" ",end="")
#     for j in range(1,noc+1):
#         print("*",end="")
#     print()
#     if i<n:
#         noc-=1
#     else:
#         noc+=1 
# print("=====================\n")


# # 6.Reverse K Pattern
# print("6.Reverse K Pattern \n")
# noc=n
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#             print(" ",end="")
#     for j in range(1,noc+1):
#         print("*",end="")
#     print()
#     if i<n:
#         noc-=1
#     else:
#         noc+=1 
# print("=====================\n")



# 7.ButterFly Pattern
print("7. ButterFly Pattern \n")
noc=1
nor=n*2-1
for i in range(1,n*2):
    for j in range(1,n*2):
        if(j<=noc or j>=nor):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    if i<n:
        noc+=1
        nor-=1
    else:
        noc-=1 
        nor+=1 
print("=====================\n")


# 8. Sand Clock
print("8. sand Clock Pattern")
# n=int(input("ENter n: "))
noc=n
for i in range(1,n*2):
    for k in range(1,n-noc+1):
        print(" ",end="")
    for j in range(noc*2,0,-1):
        print("*",end="")
    print()
    if(i<n):
        noc-=1
    else:
        noc+=1
print("========================\n")


