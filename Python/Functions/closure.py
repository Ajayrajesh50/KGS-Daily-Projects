def outer():
    print("Entering outer")
    print("Processing")
    
    def inner():
        print("Entering Inner")
        print("Processing")
        print("leaving inner")
    return inner
ptr1=outer()
print(ptr1)     #MA of inner function
ptr1()          #invoke the inner function              