n=int(input("Enter n: "))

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
        

# #4. Inverted Special Pyramid
# print("4. Inverted Special Pyramid")

# for i in range(1,n+1):
#     for k in range(1,i):
#         print(" ",end=" ")
#     for j in range(i,((n*2)-i)+1):
#         print(i,end=" ")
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
print("7. Combinational LHS\n")
noc=1
for i in range(1,n*2):
    for j in range(1,noc+1):
        print(noc,end=" ")
    print()
    if(i<n):
        noc+=1
    else:
        noc-=1
print("======================\n")




# #8.      
# print("8. \n")
# noc=1
# nor=(n*2)-1
# for i in range(1,n+1):
#     for j in range(1,n*2):
#         if(j<=noc or j>=nor):
#             print(i,end=" ")
#         else:
#             print(" ",end=" ")
    
#     noc+=1
#     nor-=1
   
#     print()
        
# print("======================\n")



# #9.      
# print("9. \n")
# noc=n
# nor=n
# for i in range(1,n+1):
#     for j in range(1,n*2):
#         if(j<=noc or j>=nor):
#             print(i,end=" ")
#         else:
#             print(" ",end=" ")
    
#     noc-=1
#     nor+=1
   
#     print()
        
# print("======================\n")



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


# #14. 
# print("14.   \n")
# for i in range(n,0,-1):
#     for j in range (i,1-1,-1):
#         print(j,end=" ")
#     print()
# print("===========================\n")


# #15. 
# print("15.   \n")
# for i in range(1,n+1):
#     for j in range (i,n+i):
#         print(j,end=" ")
#     print()
# print("===========================\n")


# #16. 
# print("16.   \n")
# for i in range(n,0,-1):
#     for j in range ((n+i)-1,i-1,-1):
#         print(j,end=" ")
#     print()
# print("===========================\n")


#17. 
# print("17.   \n")
# noc=1
# for i in range(1,n*2):
#     for j in range (noc, 1-1,-1):
#         print(j,end=" ")
#     if(i<n):
#         noc+=1
#     else:
#         noc-=1
#     print()
# print("===========================\n")



# #18. 
# print("18.   \n")
# noc=1
# for i in range(1,n*2):
#     for k in range(n,noc,-1):
#         print(" ",end=" ")
#     for j in range ((noc*2)-1, 1-1,-1):
#         print(j,end=" ")
#     if(i<n):
#         noc+=1
#     else:
#         noc-=1
#     print()
# print("===========================\n")


# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i%2!=0:
#             print(j,end=" ")
#         else:
#                 print(n-j+1,end=" ")
#     print()

