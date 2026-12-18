# for i in range (3):
url=(input("please enter the website URL: "))

#     if(url=="www.google.com"):
#         print("Open Google")
#     elif(url=="www.facebook.com"):
#         print(" Open Facebook")
#     elif(url=="www.whatsapp.com"):
#         print(" Open Whatsapp")
#     elif(url=="www.instagram.com"):
#         print(" Open Instagram")
#     elif(url=="www.linkedIn.com"):
#         print(" Open Linkedin")

#     else:
#         print("Please enter the valid Website URL")
    
print("---------Shorthand elif ladder---------")

res= "Open Google" if(url=="www.google.com") else ("Open Facebook") if(url=="www.facebook.com") else ("Open Whatsapp") if(url=="www.whatsapp.com") else ("Open Instagram") if(url=="www.instagram.com") else "Enter the valid website url"
print(res)