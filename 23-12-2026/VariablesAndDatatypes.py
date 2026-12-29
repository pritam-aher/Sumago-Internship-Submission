# Part 1: Variables and Data Types
# Q1. Student Personal Information
# Create four variables to store your:
# • Name
# • Age
# • City
# • Qualification
# Print all four variables.

# Name = "Pritam"
# Age = 22
# City = "Nashik"
# Qualification = "BE Computer"

# print("Name of the student :-",Name)
# print("Age of the student :- ",Age)
# print("City of the student :-",City)
# print("Qualification of the student :-",Qualification)

# Q2. Sum of Two Numbers
# Create two variables to store two numbers and print their sum.

# a=10
# b=10
# print("sum of var a+B :-",a+b)


# Q3. Identify Data Types
# Write a Python program to identify the data types of the following variables using the type() function.
# a = 100\nb = 25.5\nc = "Python"\nd = True

# a = 100
# nb = 25.5
# nc = "Python"
# nd = True

# print(type(a))
# print(type(nb))
# print(type(nc))
# print(type(nd))

# Q4. User Input and Data Types
# Take the following information from the user:
# • Name
# • Age
# • Percentage
# Print the entered values along with their data types.

# name = str(input("Enter ur Name :- "))
# print(name)

# age = int(input("Enter ur Age :-"))
# print(age)

# percentage = float(input("enter ur percentage :-"))
# print(percentage)




# Q5. Arithmetic Operations
# Create two integer variables and perform the following operations:
# • Addition
# • Subtraction
# • Multiplication
# • Division
# • Floor Division
# • Modulus

# num1 = 10
# num2 = 20
# print("Addition",num1+num2)
# print("Subtraction",num1-num2)
# print("Multiplication",num1*num2)
# print("Division",num1/num2)
# print("Floor Division",num1//num2)
# print("Modulus",num1%num2)

# Q6. Calculate Average
# Take two numbers from the user and calculate their average
# num3 =int(input("Enter 1st Number :-"))
# num4 =int(input("Enter 2nd Number :-"))

# print("Average of Two number is :-",(num3+num4)/2)



# Q7. Student Information System
# Write a Python program to take the following details from a student:
# • Student Name
# • Roll Number
# • Age
# • Course
# • Percentage
# Display all student details in a proper format.

# Sname = input("Enter ur Name :-")
# SrollNum = input("Enter ur Roll No :-")
# Sage = input("Enter ur Age :-")
# Scourse = input("Enter ur Course :-")
# Spersentage = input("Enter ur Percentage :-")

# print("Student Name :-",Sname)
# print("Student Roll Number :-",SrollNum)
# print("Student Age :-",Sage)
# print("student Course :-",Scourse)
# print("Student Percentage :-",Spersentage)



# Q8. Multiple Variable Assignment
# Create three variables in a single line and assign values to them.
# a, b, c = 10, 20, 30\nPrint all three variables.
# a, b, c = 10, 20, 30
# print(a,b,c)

# Part 2: Operators
# Q9. Arithmetic Operators
# Take two numbers from the user and perform all arithmetic operations:
# • + Addition
# • - Subtraction
# • × Multiplication
# • ÷ Division
# • // Floor Division
# • % Modulus
# • ** Exponentiation


# num1 = int(input("Enter 1st Number :-"))

# num2 = int(input("Enter 2nd Number :- "))

# print("Addition",num1+num2)
# print("Subtraction",num1-num2)
# print("Multiplication",num1*num2)
# print("Division",num1/num2)
# print("Floor Division",num1//num2)
# print("Modulus",num1%num2)


# Q10. Relational Operators
# Take two numbers from the user and check the following conditions:
# • First number is greater than the second.
# • First number is less than the second.
# • Both numbers are equal.
# • Both numbers are not equal.
# • First number is greater than or equal to the second.
# • First number is less than or equal to the second.

# num1 = int(input("Enter 1st Number :-"))
# num2 = int(input("Enter 2nd Number :-"))

# print("First number is greater than the second :-",num1>num2)
# print("First number is less than the second :-",num1<num2)
# print("Both numbers are equal :-",num2==num1)
# print("Both numbers are equal :-",num1!=num2)
# print("First number is greater than or equal to the second :-",num1>=num2)
# print("First number is less than or equal to the second :-",num1<=num2)


# Q11. Logical Operators
# Take the age and percentage of a student. Check the following conditions using logical operators:
# • Age is greater than or equal to 18 AND percentage is greater than 60.
# • Age is greater than or equal to 18 OR percentage is greater than 60.
# • Age is NOT greater than or equal to 18

stuAge=22
stuPercentage=88.77
print("Age is greater than or equal to 18 AND percentage is greater than 60 :-",stuAge>=18 and stuPercentage>60)
print("Age is greater than or equal to 18 OR percentage is greater than 60:-", stuAge<=18 or stuPercentage<60)
print("Age is NOT greater than or equal to 10 :- ", not (stuAge >= 18))

# Q12. Assignment Operators
# Create a variable a = 20. Perform the following operations using assignment operators:
# • Add 10 to a.
# • Subtract 5 from a.
# • Multiply a by 2.
# • Divide a by 5.
# • Find the modulus of a by 3.
# Print the value after every operation.
a = 20
a += 10
print(a)

a -=5
print(a)
a *=2
print(a)
a /=5
print(a)
a %=3

# Q13. Membership and Identity Operators
# Perform the following tasks:
# • Create a string "Python Programming" and check whether "Python" is present in it using in.
String1 = "Python Programming"
print("Python" in String1)
# • Check whether "Java" is present using not in.
print("java" not in String1)
# • Create two variables with the same value and check them using is
a = 100
b = a
print(a is b)
# • Check the identity of two different variables.
x=[20,10,30]
y=[20,10,30]
print(x is y)
print(x is not y)








# Part 3: Conditional Statements
# Q14. Positive, Negative or Zero
# Take a number from the user and check whether it is positive, negative, or zero. Use if, elif and else.
# Q15. Even or Odd Number
# Take an integer from the user and check whether it is even or odd.
# Q16. Greatest of Three Numbers
# Take three numbers from the user and find the greatest number using conditional statements.
# Q17. Student Grade Calculator
# Take student marks as input and display the grade according to the following criteria:
# Percentage
# Grade
# 90–100
# 80–89
# A+
# A
# 70–79
# 60–69
# B
# C
# 35–59
# Below 35
# D
# Fail
# Also check that marks are not below 0 or above 100
# Q18. Simple Calculator
# Create a calculator using conditional statements. Take two numbers and one operator (+, -, ×, ÷) from the
# user. Perform the operation according to the selected operator. If the user enters an invalid operator, display
# Invalid Operator. Also handle division by zero