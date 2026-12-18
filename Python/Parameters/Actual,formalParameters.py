#Actual and Formal Parameters
#Arguments passing


# class Demo:
#     def disp(self,a,b):
#         print("a: ",a)
#         print("b: ",b)

#         print("Before swapping")
#         temp=a
#         a=b
#         b=temp
#         print("After Swapping")
#         print("a: ",a)
#         print("b: ",b)
# d1=Demo()
# x=10
# y=20
# print("x: ",x)
# print("y: ",y)

# d1.disp(x,y)
# print("x: ",x)
# print("y: ",y)



#
class Demo:
    # def disp(self,x,y,z):
    def disp(self,x=11,y=22,z=33):          #default Argument
        print("x: ",x)
        print("y: ",y)
        print("z: ",z)
        print()

d1=Demo()
a=10
b=20
c=30

d1.disp(a,b,c)    #10,20,30
d1.disp(b,c,a)    # 20,30,10

# d1.disp(a,b)    #Error positional
d1.disp(a,b)    #10,20,33

# d1.disp(a)      #Error
d1.disp(a)      # 10,22,33


d1.disp(b,c)     #20,30,33     
d1.disp(y=b,z=c)
d1.disp(x=a,y=b,z=c)          #keyword argument


