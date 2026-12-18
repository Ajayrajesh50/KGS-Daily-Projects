Bal_amt=10000
PIN=1234
last_4_no=8558
OTP=9900
print("\nHi ,Welcome  \n")
print("Please Insert Your Card\n\n")

print("Please select the region")
print("1. Domestic")
print("2. International")

while True:
    Nation=int(input())
    if(Nation==1):
        print("\nSelect your Language")
        print("1. English")
        print("2. Kannada")
        print("3. Hindi")
        language=int(input())

        if language==1:
            print("\nSelect Your Account Type")
            print("1.Savings")
            print("2.Current")
            while True:
                account=int(input())
                if(account==1):
                    print("\n Select the Option")
                    print("1. Balance Enquiry")
                    print("2. Deposit")
                    print("3. Withdraw Amount")
                    print("4. Green Pin Generation")
                
                    option=int(input())
                    if(option==1):      #Balance Enquiry
                        print("\nAvailable  Balance  \n",Bal_amt)
                        break
                        

                    elif(option==2):    #Deposit
                        deposit=int(input("\nPlease Enter the Amount to be Deposit: \n"))
                        if(deposit%100==0):
                            user_pin=int(input())
                            if(user_pin==PIN):
                                Bal_amt=Bal_amt+deposit
                                print("Current Balance: \n",Bal_amt)
                                break
                        else:
                            print("The amount should be in the Multiples of 100")

                    elif(option==3):    #Withdraw
                        withdraw=int(input("\nPlease Enter the Amount to be Withdraw: \n"))
                        if(withdraw%100==0 and withdraw>0 and withdraw<=Bal_amt):
                            user_pin=int(input())
                            if(user_pin==PIN):
                                Bal_amt=Bal_amt-withdraw
                                print("Remaining Balance: \n",Bal_amt)
                                break
                        else:
                            print("The amount should be in the Multiples of 100")

                    elif(option==4):
                        acc_no=int(input("\nEnter the last 4 digits of your Bank Account Number\n"))
                        if(acc_no==last_4_no):
                            user_otp=int(input("Enter the OPT that has been sent to your linked Ph. No\n"))
                            if(user_otp==OTP):
                                green_pin=int(input("Enter your 4 Digits New PIN Number"))
                                PIN=green_pin
                        else:
                            print("Enter the Valid last 4 digits of account Number")

                    else:
                        print("Enter the Valid Option")
                    break

                        

                elif(account==2):
                    print("Current Account is not Supported")
                    print("Please choose 1. for savings")
                

        elif(language==2):
            print("Kannada language is not Supported")
            print("Please choose 1. for English")

        elif language==3:
            print("Hindi language is not Supported")
            print("Please choose 1. for English")

        else:
            print("Please print the valid Option")

    elif(Nation==2):
        print("International Transactions are not Supported")
        print("Please press 1 for Domestic")
    else:
        print()
        
    

