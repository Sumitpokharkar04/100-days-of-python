import random

random_number = random.randint(1,10)
# print(random_number)

random_random = random.random()
# print(random_random)

#let's make a head and tails coin

heads_tails = random.randint(0,1)
if heads_tails==0:
    print("Heads")
else:
    print("Tails")



#=========================================================================================#



#Python - lists are same as arrays in js difference is we get alot of flexibility do things and alot of inbuilt functions

students=["raj","sahil","abhijeet","sumit","omkar"]

print(students[3])

students.append("omkya")

print(students[-1])

students.extend(["amlya","pankaj"])#extends the current list with multiple items

# print(students)

students.insert(0,"kahi lok =>")

students.remove("sahil")#index nahi direct value input karaychi aste
print(students)

print(students.pop(2))

#=========================RANDOM PERSON CHOOSER TO PAY RESTAURANT BILL=====================#

count = 0
for i in students:
    count+=1

pay_bill=random.randint(0,count-1)

print(f"person who will pay bill is {students[pay_bill]}")

print(random.choice(students))
print(len(students))#gives the length of a list

fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pears"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]

dirty_dozen = [fruits, vegetables]

print(dirty_dozen[1][1])#Here first parameter selects sub-list and second parameter chooses the item inside that list