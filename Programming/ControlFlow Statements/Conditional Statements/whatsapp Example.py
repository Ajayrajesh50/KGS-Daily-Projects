print("Enter 1 for Messaging ")
print("Enter 2 for Status")
print("Enter 3 for Calls")
tab_num=int(input("Please enter the Tab you want to open: "))

if(tab_num==1):
    print("Prajwal, Baba , Bhavana")
    for i in range(3):
        name=input(("Please select the contact:  "))
        if(name=="Prajwal"):
            msg=input(("Do you want to message yes/no: "))
            if(msg=="yes"):
                print("Hi " +name)
                print("Your Msg is Displayed Here")
            else:
                print("No Msg")

        elif(name=="Baba"):
            msg=input(("Do you want to message yes/no: "))
            if(msg=="yes"):
                print("Hi " +name)
                print("Your Msg is Displayed Here")
            else:
                print("No Msg")

        elif(name=="Bhavana"):
           msg= input(("Do you want to message yes/no: "))
           if(msg=="yes"):
                print("Hi " +name)
                print("Your Msg is Displayed Here")
           else:
                print("No Msg")
        else:
            print("Invalid or he is not in your contact")

elif(tab_num==2):
    print(''' 
    Enter 1 for view status
    Enter 2 for Upload Status
    Enter 3 for Delete Status
''')
    status=int(input("Enter the your choice for the status: "))
    if(status==1):
        print("Status are Open")
    elif(status==2):
        print("Please select to upload your status")
    elif(status==3):
        print("please select to select your status")
    else:
        print("Please Enter the valid choice")

elif(tab_num==3):
    print("Prajwal, Baba , Bhavana")
    name=input(("Please select the contact:  "))
    if(name=="Prajwal"):
       print("Enter video for video call or audio for audio call")
       call= input(("Do you want to make video call or Audio call: "))
       
       if(call=="video"):
            print("You are connected to video call")
       elif(call=="audio"):
           print("You are connected to Audio call")
       else:
           print("Please select either video or Audio")
          


else:
    print("Please Enter the Valid tab Number")