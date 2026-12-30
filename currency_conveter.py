INR = 92.50 
USD = 1.00
currency = input("which currency do you want to convert to? (USD/INR): ").upper().strip()
amount = float(input("Enter the amount: "))
if currency == "USD":
    converted_amount = amount / INR
    print(f"The amount in USD is: {converted_amount:.2f}")
elif currency == "INR":
    converted_amount = amount * INR
    print(f"The amount in INR is: {converted_amount:.2f}")
else:
    print("Invalid currency. Please enter either USD or INR.")