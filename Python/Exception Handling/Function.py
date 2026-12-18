def fun1():
    print('Entering fun1')
    try:
        fun2()
    except:
        print("Error in fun1()")

def fun2():
    print("Entering fun2")
    c=10/0
    print(c)
    print("leaving fun2")

print("pgm start")
fun1()
print("Pgm end")