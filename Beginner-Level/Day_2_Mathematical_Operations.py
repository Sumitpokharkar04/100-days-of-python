print(12+21)#Addition
print(5-3)#Substraction
print(5*3)#Multiplication
print(5/2)#Division and always returns a float value even if division is clean
print(5//2)#Division and always returns an integer and removes decimal values if required
print(2**3)#exponentiation in this case will give 8 as answer

#Order of Calculations => PEMDAS Rule => parenthesis() , Exponentiation(**), Multiplication(*), Division(/), Addition(+)
# and then Subtraction(-)
# Multiplication and division are at same level so the operation at more left will execute first.

print(3*3+3/3-3)

#round(number,digit) function => This function rounds up a number to the number of digits we mention if we dont give
# no.of.digits it will remove all decimals.

a = 3.14578923
print(round(a,2))

#f-strings => This is same to template literal in javascript no need of type conversion we can directly add the
# variables of different data types in a string

print(f"hey my name is sumit and value of pi is {round(a,2)}")