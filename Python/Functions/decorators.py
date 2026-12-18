# #decorator

# def Print_msg():                #MA 3000
#     print("Hi, hello Everyone")

# def outer(print1):
#     print("Entering Outer ")
#     print("processing")

#     def inner():
#         print("Entering Inner")
#         print("Processing")

#         ref = print1
#         ref()
#         print("Leaving inner")
#     return inner

# ptr1=Print_msg
# ptr2=outer(ptr1)
# ptr2()



def outer(func):
    def inner():
        print("Good Morning")
        ref=func
        ref()
        print("Session End")
    return inner

@outer
def greet():
    print("welcome to Python")

greet()