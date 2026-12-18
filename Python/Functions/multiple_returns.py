#
#Instead of Writing multiple Functions We can return Multiple Values in a single return stmt uising commas

def operators(a,b):
    r1=a+b
    r2=a-b
    r3=a*b
    r4=a/b

    return r1,r2,r3,r4

res1,res2,res3,res4=operators(10,20)
print(res1,res2,res3,res4,end="   ")
print(operators)
print(res2)
print(res3)
print(res4)
     