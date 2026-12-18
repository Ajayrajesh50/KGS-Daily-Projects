#1 No parameter  and No Return value
#2 No parameter  and with Return value
#3 parameter  and No Return value
#4 parameter  and with Return value

#1 No parameter  and No Return value
def func1():
    a=10
    b=20
    c=a+b
    print(c)
func1()

#2 No parameter  and with Return value
def func2():
    a=10
    b=20
    c=a+b
    return c
r1=func2()
print(r1)


#3 parameter  and No Return value
def func3(a,b):
    c=a+b
    print(c)
x=10
y=20
func3(x,y)

#4 parameter  and with Return value
def func4(a,b):
    c=a-b
    return c,a,b
r1,r2,r3=func4(x,y)

print(r2)
print(r3)
print(r1)