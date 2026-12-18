def fun1():
    a=10        #non-local Variable
    print(a)

    def fun2():
        nonlocal a   #  converts a from local to non local var
        a=100        #  Local Variable
        b=20
        print(b)
        print(a)

    fun2()
    print(a)

fun1()
# print(a)
