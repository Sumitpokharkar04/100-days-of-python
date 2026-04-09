#type error => when we give a certain data type as an input to a function that is not compatible
#with it then we get a type error for ex:

# print(len(1234)) This will give us error because len() do not take numbers as arguments,

#Type checking => For checking data type of character we can use a special function type()

print(type("sumit"))
print(type(1234))
print(type(3.14))
print(type(True))

#Type conversion => process of converting one data type into another

print("Number of letter in your name are : "+ str(len(input("Write your name?"))))

#We can convert one data type into another with the help of special functions
str()
int()
bool()
float()