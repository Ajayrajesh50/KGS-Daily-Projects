# n=int(input("Enter n: "))

n=4
# #1. Printing i 
# print("1. printing 'i' \n")
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(i,end=" ")
#     print()
# print("===================\n")



# #2. Printing i as LHS Inverted right angle Triangle
# print("2. Printing i as LHS Inverted right angle Triangle")

# for i in range(1,n+1):
#     for j in range(n,i-1,-1):
#         print(i,end=" ")
#     print()
# print("===================\n")


# #3. Printing i as LHS right angle Triangle
# print("3. Printing i as LHS right angle Triangle")

# for i in range(n,0,-1):
#     for j in range(n,i-1,-1):
#         print(i,end=" ")
#     print()
# print("===================\n")
        

# # #4. Inverted Special Pyramid
# print("4. Inverted Special Pyramid")

# for i in range(n,0,-1):
#     for k in range(n,i,-1):
#         print(" ",end=" ")
#     for j in range((i*2)-1,0,-1):
#         print(j,end=" ")
#     print()
# print("===================\n")
        
# #5.  Special Pyramid
# print("5. Special Pyramid")

# for i in range(n,0,-1):
#     for k in range(1,i):
#         print(" ",end=" ")
#     for j in range(i,(((n*2)-i)+1)):
#         print(i,end=" ")
#     print()
# print("===================\n")
        
        
# #6 . Combinationa RHS or Reverse K
# print("6. Combinational RHS Reverse K\n")
# noc=n
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#         print(" ",end=" ")
#     for j in range(1,noc+1):
#         print(noc,end=" ")
#     print()
#     if(i<n):
#         noc-=1
#     else:
#         noc+=1
# print("===================\n")


# #7. Combinational LHS
# print("7. Combinational LHS\n")
# noc=1
# for i in range(1,n*2):
#     for j in range(1,noc+1):
#         print(noc,end=" ")
#     print()
#     if(i<n):
#         noc+=1
#     else:
#         noc-=1
# print("======================\n")


# #8.      



# #10. 
# print("10.   \n")
# for i in range(1,n+1):
#     for j in range (1,i+1):
#         print(j,end=" ")
#     print()
# print("===========================\n")

# #11. 
# print("11.   \n")
# for i in range(1,n+1):
#     for j in range (n,i-1,-1):
#         print(j,end=" ")
#     print()
# print("===========================\n")


# #12. 
# print("12.   \n")
# for i in range(1,n+1):
#     for k in range(n,i,-1):
#         print(" ",end="")
#     for j in range (1,i+1):
#         print(j,end="")
#     print()
# print("===========================\n")



# #13. 
# print("13.   \n")
# for i in range(1,n+1):
#     for j in range (i,1-1,-1):
#         print(j,end=" ")
#     print()
# print("===========================\n")



# # 1. 
# print("1.   \n")
# noc=1
# for i in range(1,n*2):
#     for j in range (1,noc+1):
#         print(j,end=" ")
#     print()
#     if(i<n):
#         noc+=1
#     else:
#         noc-=1
# print("===========================\n")



# # 2. 
# print("2.   \n")
# noc=n
# for i in range(1,n*2):
#     for k in range(n,noc):
#         print(" ",end=" ")
#     for j in range (noc,n+1):
#         print(j,end=" ")
#     print()
#     if(i<n):
#         noc-=1
#     else:
#         noc+=1
# print("===========================\n")




# 