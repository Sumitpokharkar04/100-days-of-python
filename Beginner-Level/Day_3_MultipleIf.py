height = int(input("Your height?"))
bill =0

if height>120:
    print("you can ride")
    age = int(input("what is your age?"))
    if age<12:
        print('You are not old enough to ride')
    if 12<age<18:
        print("Teenagers have to pay $12")
        bill = 12
    elif 18<=age<50:
        print("Adults have to pay $18")
        bill = 18
    else:
        # print("Senior citizens are not allowed due to safety and health concerns")
        bill = 0

    if bill>0:
        picture = input("do you want photo; Type y for yes and n for no")
        if picture == "y":
            bill += 3
        print(f"You have to pay ${bill} ")
    else:
        print(" Sorry! Senior citizens are not allowed due to safety and health concerns")

else:
    print("grow taller before ride")


#Logical Operators
#There are 3 types of Logical Operators => and , or , not .

# and => gives true only if both values are true in the sense both values are of same type.
# or => gives true if any one value is true in the sense a single value is correct.
# not => negates or changes the current boolean value. for ex: not true => false