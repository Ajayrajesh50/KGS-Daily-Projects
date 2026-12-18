 #Character to ASCII
# data= input("Enter a Single Character: ")
# Ascii=ord(data)

# print(Ascii)

# def disp(Ascii):
#     data=chr(Ascii)
#     print(data,end=" ")


# for i in range(65,91):
#     disp(i)




#Uppercase to lowercase
# str=input("Enter the string: ")
# new_str=""

# i=0
# while(i<=len(str)-1):
#     data=str[i]
#     ascii=ord(data)

#     if ascii>=65 and ascii<=90:
#         new_ascii=ascii+32
#         conv_char=chr(new_ascii)
#         new_str=new_str+conv_char
#     else:
#         new_str=new_str+data
#     i=i+1
# print(new_str)


#lowercase to uppercase
# new_str=""
# str=input("Enter the string: ")

# i=0
# while(i<=len(str)-1):
#     data=str[i]
#     ascii=ord(data)
#     if(ascii>=97 and ascii<=122):
#         new_ascii=ascii-32
#         conv_char=chr(new_ascii)
#         new_str=new_str+conv_char

#     else:
#         new_str=new_str+data
#     i+=1
# print(new_str)



#Swap the cases
# new_str=""
# str=input("Enter the string: ")

# i=0
# while(i<=len(str)-1):
#     data=str[i]
#     ascii=ord(data)
#     if(ascii>=97 and ascii<=122):
#         new_ascii=ascii-32
#         conv_char=chr(new_ascii)
#         new_str=new_str+conv_char

#     else:
#         if(ascii>=65 and ascii<=90):
#             new_ascii=ascii+32
#             conv_char=chr(new_ascii)
#             new_str=new_str+conv_char

#     i+=1
# print(new_str)



#using for loop
# new_str=""
# str=input("Enter the string: ")

# for i in str:
  
#     ascii=ord(i)
#     if(ascii>=97 and ascii<=122):
#         new_ascii=ascii-32
#         conv_char=chr(new_ascii)
#         new_str=new_str+conv_char

#     else:
#         if(ascii>=65 and ascii<=90):
#             new_ascii=ascii+32
#             conv_char=chr(new_ascii)
#             new_str=new_str+conv_char
    
        
# print(new_str)


#strip left and right
# str=input("Enter the string: ")

# str1=str.strip()
# print(str1)
# str2=str.rstrip()
# print(str2)
# str3=str.lstrip()
# print(str3)

# str1=str.split(",")
# print(str1)



# in between strip

str=input("Enter the string: ")
new_str=""

for i in (0,len(str)):
    if(str[i]==" "):
        i+=1
    elif(str[i]=="  "):
        i+=1
    elif(str[i]=="   "):
        i+=1
    elif(str[i]=="    "):
        i+=1
    else:
        new_str=new_str+str[i]
        i+=1
print(new_str)