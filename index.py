print("Hello python")
print("Welcome to our class")
print(20)
#Four data types in python 
#1 string
#integer
#float
#boolean
#variable is a container used in storing data
#1 you dont start with a number nor a syntax except underscore
#2 you use a snake case when naming a variable(birthday_girl)
#3 Avoid using capital I and O
#4 variable name should be descriptive
#5 Avoid using python keyword when naming a variable like class 
first_name ="jide"
last_name="tewo"
occupation="driver"
street = "felani street"
age=35
print(first_name +  " " +last_name +  " " "he is a " + occupation + "he is" + str(age)  +  "years old")
print(first_name, last_name, "he is a", occupation)

Hobby= "Reading"
Name="Bisola"
print(Name  + " "  "spends"  " " + "her weekend" " " + Hobby)

occupation="Software developer"
Name="korede"
work_office="Digital fortress institute"
print(Name, "is a good" , occupation, "at" ,work_office)

skills="web-dev,Data Analytics, Data science, Graphics"
Institute= "DFI"
print(Institute, "offers tech skills like", skills)

Year= 2027
Name ="Fathia"
School= "Fountain university"
print(Name, "is going to be a graduate of" , School, "in the year", Year)

# good approach 
employee_name ="jega"
employee_age= 35
location ="Anthony ikeja Lagos"
print(f"{employee_name} is {employee_age} years old, he lives at {location}")

#string method
location = "BODE fashuna street off allen avenue lagos"
#capitalize
print(location.capitalize())
# upper
print (location.upper())
#lower 
print(location.casefold())
#index
print(location.index('s'))
#type
print(type(location))
#count
print(location.count("f"))
# find
print(location.find("a"))
# islower
print(location.islower())
# isupper
print(location.isupper())
print(len(location))

#integer
num1 =5
num2 =10
num2=3
print (num1 + num2)
print(num2-num1)
print (num1*num2)
print(10%3)
print(10/3)
print(10//3)
print(5**3)
#create a program that solve for the area of a triangle
# base= float(input("Enter the base of the triangle"))
# height= float(input("Enter the height of the triangle"))

# area_of_triangle= 0.5*base*height
# print(area_of_triangle)

# create a program that solve for pythagoras theorem
# create a program that solve for the area of a rectangle

#operators
#Arithmetic operators
#comparison operators
#<,>,>=,<=, == =, !=
#logic operators
# and 
# true and true = true
# true and false = false
# false and true =false
#false and false= false
# Or
#true or true =true
#true + false =true
# false + false= false
#false + true = true

# x=10
# y=12
# z=15
# if x>y and x>z:
#     print(f"{y} is greater than {x}")
# elif y>x and y>z:
#     print(f"{z} is greater than {y}")
# elif z>y and z>x:
#     print (f"{z} is the largest number")
# else:
#     print(f"Invalid option")

# a=int(input("Enter a number for x:"))
# b=int(input("Enter a number for x:"))
# c=int(input("Enter a number for x:"))
# if a>b and a>c:
#     print(f"a is the largest number")
# elif b>a and b>c:
#     print(f"b is the largest number")
# elif c>b and c>a:
#     print (f"c is the largest number")
# else:
#     print(f"Invalid option")

# voters_age = int(input("enter your age:"))
# age_of_voting=18
# voters_name= input("Enter your name")

# if voters_age > age_of_voting:
#     print(f" {voters_name} is eligible for voting")
# else:
#     print(f" {voters_name} is Not eligible")

    # school grading system
# grade = input("Enter your grade(A,B,C,D,E)").lower()

# if grade == "a":
#     print("Excellent!!! you scored an A")
# elif grade == "b":
#     print ("very good you scored b")
# elif grade == "c":
#     print("good you scored c")
# elif grade == "d":
#     print("fair you scored d")
# elif grade == "f":
#  print("poor you failed")
# else:
#  print("invalid input")

 #Data structure
 # 1 list[]
 # 2 tuple()
 # 3 set {}
 # 4 dictionary {}

 # list are ordered , changeable and allow duplicates values
bride_list = ["yam", "dates","rice", "clothes", "bags", "shoes"]
print(bride_list)
print(bride_list[0])
print(bride_list[1])


print(bride_list[-1])
print(bride_list[-3])

print(bride_list[1:5])
print(bride_list[0:2])
# list operators in python
# pop
# print(bride_list.pop())
print(bride_list)
bride_list.pop()
print(bride_list)


























# set
# set are unordered collection of unique elements
# we uses curly braces to create a set
# set doesnt allow duplicate value
new_set = {4,6,12,6,7,12,4,8}
print(new_set)
# adding to set
new_set.add(15)
print(new_set)
# remove
new_set.remove(4)
print(new_set)

#union of set
set_a= {5,7,9}
set_b= {4,6,8}
members = set_a | set_b
print(members)
# intersection
set_c = {1,2,3}
set_d = {4,7,3}

new_members = set_c & set_d
print(new_members)

# difference of a set
set_e = {5,7,8,10}
set_f ={4,5,9,12}
difference_of_set = set_e - set_f
print(difference_of_set)

# while loop in python is used to repeatedly execute a block of code if the guven condition is true
# day = 1
# while day <=7:
#     print(f"today is the {day}day of the week ")
#     day +=1
    # day = day + 1
    # day -=1
    # ++day

days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "saturday", "sunday"]
day= 0
while day < len(days_of_week):
 print(f"{days_of_week[day]} is the {day + 1} is the day of the week")
 day +=1