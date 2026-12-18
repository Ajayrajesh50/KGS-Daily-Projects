Bal_amt=10000
PIN=1234
last_4_no=8558
OTP=9900
session_active=True

print("\nHi ,Welcome  \n")
print("Please Insert Your Card\n\n")

print("Please select the region")
print("1. Domestic")
print("2. International\n")

while session_active:
    region=int(input())
    if(region==1):
        print("\nSelect your Language")
        print("1. English")
        print("2. Kannada")
        print("3. Hindi\n")

        while session_active:
            language=int(input( "\n"))


            if language==1:
                print("\nSelect Your Account Type")
                print("1.Savings")
                print("2.Current\n")

                while session_active:
                    account=int(input("Enter 1 for Savings: \n"))
                    if(account==1):
                        print("\n Select the Option")
                        print("1. Balance Enquiry")
                        print("2. Deposit")
                        print("3. Withdraw Amount")
                        print("4. Change PIN")
                        print("5. Green Pin Generation\n")

                        while session_active:
                            option=int(input("Enter Your Option \n"))
                            if(option==1): 
                                user_pin=int(input("Enter the PIN\n"))
                                if(user_pin==PIN):     #Balance Enquiry
                                    print("\nAvailable  Balance  \n",Bal_amt)
                                    session_active=False
            
                                else:
                                    print("Invalid PIN")
                                
                                

                            elif(option==2):    #Deposit
                                deposit=int(input("\nPlease Enter the Amount to be Deposit: \n"))
                                if(deposit % 100==0):
                                    user_pin=int(input("Enter the PIN\n"))
                                    if(user_pin==PIN):
                                        Bal_amt=Bal_amt+deposit
                                        print("Current Balance: \n",Bal_amt)
                                        session_active=False
                                    else:
                                        print("Invalid PIN")
                                        
                                else:
                                    print("The amount should be in the Multiples of 100")

                            elif(option==3):    #Withdraw
                                withdraw=int(input("\nPlease Enter the Amount to be Withdraw: \n"))
                                if(withdraw%100==0 and withdraw>0):
                                    if(withdraw<=Bal_amt):
                                        user_pin=int(input("Enter the PIN\n"))
                                        if(user_pin==PIN):
                                            Bal_amt=Bal_amt-withdraw
                                            print("Remaining Balance: \n",Bal_amt)
                                            session_active=False
                                        else:
                                            print("Invalid PIN")
                                    else:
                                        print("Insufficient Balance")
                                        
                                else:
                                    print("The amount should be in the Multiples of 100")

                            elif(option==4):
                                user_pin=int(input("Enter the PIN\n"))
                                if(user_pin==PIN):     #Balance Enquiry
                                    new_PIN=int(input("Enter the New PIN\n"))
                                    print("\nThe new_PIN is: ",new_PIN)
                                    session_active=False
                                else:
                                    print("Invalid PIN")

                            elif(option==5):
                                acc_no=int(input("\nEnter the last 4 digits of your Bank Account Number\n"))
                                if(acc_no==last_4_no):
                                    user_otp=int(input("Enter the OPT that has been sent to your linked Ph. No\n"))
                                    if(user_otp==OTP):
                                        green_pin=int(input("Enter your 4 Digits New PIN Number"))
                                        PIN=green_pin
                                        print("Green PIN generated successfully")
                                        session_active=False
                                else:
                                    print("Enter the Valid last 4 digits of account Number")

                            else:
                                print("Enter the Valid Option\n")
                            
                    elif(account==2):
                        print("Current Account is not Supported\n")
                        print("Please choose 1. for savings")

                    else:
                        print("Invalid account\n")
                        print("Please Enter the Valid Account")
                    

            elif(language==2):
                print("Kannada language is not Supported\n")
                print("Please choose 1. for English")

            elif language==3:
                print("Hindi language is not Supported\n")
                print("Please choose 1. for English")

            else:
                print("Please print the valid Language\n")

    elif(region==2):
        print("International Transactions are not Supported\n")
        print("Please press 1 for Domestic")
    else:
        print("Invalid region\n")

