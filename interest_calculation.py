# Get investment amount: must be > 0 and < 50,000
investment = 0
while investment <= 0 or investment >= 50000:
    investment = int(input("Enter investment amount (1 to 49,999): "))
    if investment <= 0 or investment >= 50000:
        print("Invalid amount. Please enter a value between 1 and 49,999.")

# Get interest rate: must be > 0 and < 15
interest_rate = 0
while interest_rate <= 0 or interest_rate >= 15:
    interest_rate = float(input("Enter interest rate (0.1 to 14.9): "))
    if interest_rate <= 0 or interest_rate >= 15:
        print("Invalid rate. Please enter a value between 0.1 and 14.9.")

# Get number of years: must be > 0 and < 50
years = 0
while years <= 0 or years >= 50:
    years = int(input("Enter number of years (1 to 49): "))
    if years <= 0 or years >= 50:
        print("Invalid number of years. Please enter a value between 1 and 49.")

# convert years to months
months = years * 12
future_value = investment * (1 + interest_rate / 100) ** years
print(f"Future value: ${future_value:,.2f}")
print(f"Total months: {months}")

#calculate compound monthly total
monthly_interest_rate = interest_rate / 100 / 12
monthly_future_value = investment * (1 + monthly_interest_rate) ** months
print(f"Monthly future value: ${monthly_future_value:,.2f}")        

#check if current month is end of year
if months % 12 == 0:
    print(f"End of year {months // 12}: Future value: ${future_value:,.2f}")

# final output
print(f"Total investment: ${investment:,.2f}")
print(f"Annual interest rate: {interest_rate:.2f}%")
print(f"Number of years: {years}")
print(f"Future value: ${future_value:,.2f}")
print("completed by, Ronnie Martin")