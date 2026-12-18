pos=int(input("Enter the n: "))

#while Decrementing
# def While_decrementing(pos):
#     n1,n2=0,1
#     print("While Decrementing")
# #     while(pos>0):
#         print(n1,end=" ")
#         temp=n1+n2
#         n1=n2
#         n2=temp
#         pos-=1
#     print("\n")

# def While_Incrementing(pos):
#     i=1
#     n1,n2=0,1
#     print("While Incrementing")
#     while(i<=pos):
#         print(n1,end=" ")
#         temp=n1+n2
#         n1=n2
#         n2=temp
#         i+=1
#     print("\n")


#Incrementing for

def Incrementing_for(pos):
    n1,n2=0,1
    print("While Incrementing")
    for i in range(1,pos+1):
        print(n1,end=" ")
        temp=n1+n2
        n1=n2
        n2=temp
    print("\n")


#decrementing for

def decrementing_for(pos):
    n1,n2=0,1

    print("While decrementing")
    for i in range(pos,0,-1):
        print(n1,end=" ")
        temp=n1+n2
        n1=n2
        n2=temp
    print("\n")

# While_decrementing(pos)
# While_Incrementing(pos)

decrementing_for(pos)
Incrementing_for(pos)


