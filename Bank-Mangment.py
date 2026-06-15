#Bank information
bank_name = "Habbib bank"
branch_name = "North Nazimabad"
branch_code = 2541652
city = "Karachi"
#Customer information
customer_name = "Anooshay Khan"
father_name = "Kamran Khan"
Age = 14
phone_number = "03254125875"
email_address = "anooshaykhan@gmail.com"
#Account Informaion
account_number = 201552025
accountype = "saving account"
currency = "PKR"
account_balance  = 56000
loan_amount = 4000
atmcard_number = 123456789
#Account Status
account_active_status = "True"
loan_aproved_status = "True"

#output
print("=================================================================")
print("Wellcome",customer_name,"to",bank_name)
print("Father Name:",father_name,"|age:",Age)
print("Branch Name:",branch_name,"|Branch Code:",branch_code)
print("Phone Number:",phone_number,"|Email Address:",email_address)
print("Current Balance:",account_balance,currency)
print("Loan Amount Approved:",loan_amount,currency)
print("Account Active Status:",account_active_status)
print("Loan Approved Status:",loan_aproved_status)
print("=====================================================================")
print("Account Information")
print("=====================================================================")
print("Old Balance:",account_balance,currency)
print("Updated Balance:",account_balance + loan_amount,currency)
