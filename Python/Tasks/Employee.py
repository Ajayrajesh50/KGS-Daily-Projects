#1. Employee ID generator
class Employee:
    company_name="KGS"
    employee_count=0

    def __init__(self,employee_name,department):
        self.employee_name=employee_name
        self.department=department
        Employee.employee_count += 1
        self._employee_number = Employee.employee_count


    def generate_employee_id(self):
        employee_id= f"{Employee.company_name}{self._employee_number:03d}"
        return employee_id

emp1=Employee("Ajay","IT")
emp2=Employee("Prajwal","Intern")
emp3=Employee("Baba","Senior Developer")

print("1. EMPLOYEE ID GENERATOR")
for emp in (emp1, emp2, emp3):
    print("Name:", emp.employee_name)
    print("Department:", emp.department)
    print("Employee ID:", emp.generate_employee_id())
    print()
print("Total employees:", Employee.employee_count)
print("===================================\n")




#2.Email Validator
print("2. Email Validator")
email=input("Enter the email: ")

username,domain_part=email.split("@")
domain_name,extension=domain_part.rsplit(".")

def user_email():
    print("Username:", username)
    print("Domain name:", domain_name)
    print("Extension:", extension)
    print("Reverse: ",email[::-1])

user_email()
print("=========================\n")


#3.Aadhaar Number Formatter

print("Adhaar Number Formater")
number=(input("Enter your Aadhhar Number: "))

def Aadhaar():
    print("first: ",number[:4])
    print("middle: ",number[4:8])
    print("last: ",number[8:])
    print("last: ",number[-4:])
    print("Formated Aadhar: ",number[:4],"-",number[4:8],"-",number[8:])
Aadhaar()
print("=========================\n")






# 4. COMPANY NAME ANALYZER

print("\nCOMPANY NAME ANALYZER")
company = input("Enter company name: ")

print("First character:", company[0])
print("Last character:", company[-1])
print("Every second character:", company[::2])
print("Reverse:", company[::-1])
print("Total characters:", len(company))
print("=========================\n")


# 5. PASSWORD STRING CHECKER

print("\nPASSWORD STRING CHECKER")
password = input("Enter password: ")

print("First character:", password[0])
print("Last character:", password[-1])
print("Middle characters:", password[1:-1])
print("Reverse:", password[::-1])
print("Password length:", len(password))
print("=========================\n")




# 6. MOVIE TICKET GENERATOR

print("\nMOVIE TICKET GENERATOR")
movie = input("Enter movie name: ")

print("First five characters:", movie[:5])
print("Last four characters:", movie[-4:])
print("Reverse:", movie[::-1])
print("Characters from index 2 to 7:", movie[2:8])
print("=========================\n")


# 7. VEHICLE REGISTRATION NUMBER
print("\nVEHICLE REGISTRATION NUMBER")

vehicle_number = input("Enter vehicle registration number (e.g. KA01AB1234): ")

print("State code:", vehicle_number[:2])
print("RTO code:", vehicle_number[2:4])
print("Series:", vehicle_number[4:6])
print("Vehicle number:", vehicle_number[6:])
print("=========================\n")





# 8. BANK ACCOUNT MASKING
print("\nBANK ACCOUNT MASKING")

account_number = input("Enter account number: ")
print("Masked account number:", "*" * (len(account_number) - 4) + account_number[-4:])
print("=========================\n")



# 9. STUDENT ROLL NUMBER
print("\nSTUDENT ROLL NUMBER")

roll_code = input("Enter student roll number (e.g. AIML20260045): ")
print("Department:", roll_code[:4])
print("Admission year:", roll_code[4:8])
print("Roll number:", roll_code[8:])
print("=========================\n")




# 10. WEBSITE URL ANALYZER
# Example: https://www.google.com

print("\n10. WEBSITE URL ANALYZER")
url = input("Enter website URL: ")

protocol, remainder = url.split("://", 1)
website_part = remainder.removeprefix("www.")
website_name, extension = website_part.rsplit(".", 1)

print("Protocol:", protocol)
print("Website name:", website_name)
print("Extension:", extension)
print("=========================\n")   



# 11. USERNAME GENERATOR
# Example inputs: Sandhya and Kumar
# Expected username: sandhya.kumar ; initials: SK

print("\nUSERNAME GENERATOR")
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")

username = first_name.lower() + "." + last_name.lower()
initials = first_name[0].upper() + last_name[0].upper()

print("Username:", username)
print("Initials:", initials)
print("=========================\n")




# 12. PRODUCT CODE DECODER
# Example: LAP2026500HP
# category(3) + year(4) + price(3) + brand(2)

print("\nPRODUCT CODE DECODER")
product_code = input("Enter product code (e.g. LAP2026500HP): ")

print("Category:", product_code[:3])
print("Manufacturing year:", product_code[3:7])
print("Price:", product_code[7:10])
print("Brand:", product_code[10:])
print("=========================\n")




# 13. OTP VERIFICATION
# Example: 458963

print("\nOTP VERIFICATION")
otp = input("Enter OTP: ")

print("First digit:", otp[0])
print("Last digit:", otp[-1])
print("Reversed OTP:", otp[::-1])
print("Every alternate digit:", otp[::2])
print("=========================\n")




# 14. CORPORATE ID CARD
# Example: KGS-BLR-PYT-101

print("\nCORPORATE ID CARD")
employee_code = input("Enter employee code (e.g. KGS-BLR-PYT-101): ")
company_code, branch, technology, employee_number = employee_code.split("-")

print("Company code:", company_code)
print("Branch:", branch)
print("Technology:", technology)
print("Employee number:", employee_number)
print("=========================\n")




# 15. STRING CHALLENGE (NO BUILT-IN FUNCTIONS)

print("\nSTRING CHALLENGE")
text_value = "PythonProgramming"

print("Python:", text_value[:6])
print("Programming:", text_value[6:])
print("Every alternate character:", text_value[::2])
print("Every third character:", text_value[::3])
print("Reverse:", text_value[::-1])
print("First 8 characters:", text_value[:8])
print("Last 6 characters:", text_value[-6:])
print("Characters from index 4 to 12:", text_value[4:13])
print("From index 10 to end:", text_value[10:])
print("Except first and last:", text_value[1:-1])
print("=========================\n")




# 16. IPL MATCH CODE
# Example: RCBvsCSK2026
# Team1(3) + 'vs' (2) + Team2(3) + Year(4)

print("\nIPL MATCH CODE")
match_code = input("Enter match code (e.g. RCBvsCSK2026): ")

team1 = match_code[:3]
team2 = match_code[5:8]
match_year = match_code[8:]

print("Team 1:", team1)
print("Team 2:", team2)
print("Match Year:", match_year)
print("Reverse Code:", match_code[::-1])
print("=========================\n")