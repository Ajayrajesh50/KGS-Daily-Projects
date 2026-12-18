# a=10
# def func1():
#     #print(a)
#     a=100
#     print(a)
#     b=20
#     print(b)

# def func2():
#     print(a)
#     a=1000
#     print(a)
#     c=30
#     print(c)

# print(a)    #10
# func1()     #100  //20
# func2()     #1000    //30
# print(a)    #10

# print("======================")

a=143
def func1():
    global a
    print(a)
    a=100
    print(a)
    b=20
    print(b)
    
func1()
