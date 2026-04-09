#Note: Every input is a string to start with so if we take number as input we must change it into integer or float.
print("Welcome to the Tip Calculator")
Total_Bill=float(input("What was the total Bill?"))
Tip = float(input("How much tip would you like to give(in percentage) 10,12,15 ?"))
People = float(input("How many people to split the bill ?"))

Bill_with_tip = (Total_Bill+(Total_Bill/100*Tip))

Bill_Each_person = (Bill_with_tip/People)

print(f"Bill each person will pay is {round(Bill_Each_person,2)}")

