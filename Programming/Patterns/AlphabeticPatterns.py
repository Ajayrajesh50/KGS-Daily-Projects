# #Examples

# print(ord('A'))     #65
# print(ord('z'))     #122
# print(ord(' '))     #32
# # print(ord(''))    #Error

# print(chr(100))     #d
# print(chr(72))      #H
# print(chr(0))       #space/Nothing
# print(chr(12345))   #some random symbol
# print(chr(-12345))  #Error
#print("========================\n\n")


n=4

#1.
print("1.  \n")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(chr(64+i),end=" ")
    print()
print("=====================\n")

#2.
print("2.  \n")
for i in range(1,n+1):
    for j in range(n,i-1,-1):
        print(chr(96+j),end=" ")
    print()
print("=====================\n")

#3.
print("3.  \n")
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i%2!=0):
            print(chr(64+j),end=" ")
        else:
            print(chr(96+j),end=" ")
    print()
print("=====================\n")


#4.
print("4.  \n")
for i in range(1,n+1):
    for j in range(i,n+1):
        print(chr(96+j),end=" ")
    print()
print("=====================\n")



5.
print("5.  \n")
for i in range(n,0,-1):
    for k in range(1,i):
        print(" ",end="")
    for j in range(n,i-1,-1):
         if(i==1 or j==n or i==j):
            print(chr(96+i),end=" ")
         else:
             print(" ",end=" ")
    print()
print("=====================\n")


# #6.
print("6.  \n")
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print(chr(96+i),end=" ")
        else:
            print(" ",end=" ")
    print()
print("=====================\n")



#7.
print("7.  \n")
noc=1
for i in range(1,n*2):
    for k in range(1, noc):
        print(" ",end=" ")
    for j in range(n,noc-1,-1):
        print(chr(64+noc),end=" ")
    if i<n:
        noc+=1
    else:
        noc-=1
    print()
print("=====================\n")



#8.
print("8.  \n")
noc=n
for i in range(1,n*2):

    for j in range(noc,n+1):
        print(chr(64+j),end=" ")
    if i<n:
        noc-=1
    else:
        noc+=1
    print()
print("=====================\n")
