
l1=[10,-2,[11,22], 3]  

print(10 in l1)     #True
print(11 in l1)     #False
print( [11,22] in l1)      #True
# print(11 in [11,20])      #True

s1='aAbBcd'
print('Aa' in s1)   #False
print("A" in s1)    #True
print('aA' in s1)   #True

print('9' in '99')    #True
#print(9 in 99)      # int is not iterable
print( 8 in "88")   # left operand must be int


