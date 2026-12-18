#LEGB

x=20
def fun1():
    x=10

    def fun2():
        x=15
        print(x)
    fun2()
fun1()