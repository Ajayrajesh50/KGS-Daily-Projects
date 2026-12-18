# True, False, None

# # print("--------------- AND ----------------------")
# print(10>20)   #True
# print(20<0)     #False
# print(10==10)   #True

# print(True and True and True)   #True
# print(True*10)      #10
# print(False!=(0**0))    #True
# print(None==False)      #None is != to False

# print(10 and 20 )   #20
# print(None and 25)   # None is considered as False and returns None
# print(10 and {20,34,0} and [])  #[]
 #Empty set, Lists, Tuples , objects are all as False 

# print("--------------- or ----------------------")

# print(True or True or True)     #True
# print(False and (10+5) or False or 5)   #5
# print(False or None or True)    #True
# print((True and False) or (False or 5))     #5
# print((True or False ) and False and (True or False))   #False

# # print("--------------- not ----------------------")

# print(not(True))    #False
# print(not(False))   #True
# print(not(None))    #True
# print(not(() or {} or "" or 0 or 1))    #False
# print(not({}))    #True
# print(not(10))  #False
# print(not(not((True and False) or (15+9)) and (7>9)))   #True


x=10
y=5+5
z=5*2
print(id(x))
print(id(y))
print(id(z))    #if the values same for diff var the id's will  be same


a=10
print("Id of a=10:")
print(id(a))
a=15
print("Id of a =15")
print(id(a)) 
a=25
c=15
print(id(a)) 
print("id of 15: ") # if the values chanes new memory loc will be assigned
print(id(c))  

b=1,2,3
print(type(b))
print(id(b))

