# Here we will learn if else syntax in python

height = int(input("what is your height"))

if height>=120:
    print("you can ride the rollercoster")
    age = int(input("Enter your age"))
    if age < 12:
        print("please pay $12")
    elif 15<=age<18:
        print("please pay $15")
    else:
        print("please pay $18")
else:
    print("you have to get taller first")

print(10%2)# %=>This is called modulus operator it gives remainder

#Let's find even and odd numbers
number = int(input("write a number"))

if number%2==0:
    print("Number is even")
else:
    print("Number is odd")
