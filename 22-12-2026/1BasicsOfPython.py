# LEVEL 1: PRINT STATEMENT &amp; VARIABLES

# 1. Write a Python program to print your name.
print("Hello World..!")
print("Pritam Aher")

# 2. Print your name, age, city and college on separate lines.
print("Pritam")
print(22)
print("Nashik")
print("BVCOE&RI Nashik")


# 3. Create a variable named name, store your name in it, and print the variable.
name = "Pritam Yogesh aher"
print("my name is :-",name)

# 4. Create two variables a and b. Store 10 and 20 in them and print their addition.
a=10
b=20
print("Addition of a+b = ",a+b)


# 5. Create variables for student name, roll number and marks. Display all details.
studentName = "Pritam Yogesh Aher"
studentRoll = 22
studentMarks = 100

print("Student Name: ",studentName)
print("Student Roll No.:-",studentRoll)
print("Student Marks :",studentMarks)


# 6. Swap the values of two variables without using a third variable.
 
a=10
b=20

print("Before Swaping :-")
print("a :-",a)
print("b :-",b)

a = a + b
b = a-b
a = a-b

print("After Swaping")
print("a",a)
print("b",b)


# 7. Create a variable, print its value, update the value and print it again.
rollNo = 40
print("Value Before updating :- ",rollNo)
rollNo = 50
print("Value After Updating :- ",rollNo)


# LEVEL 2: DATA TYPES
# 8. Create variables using int, float, str and bool data types. Print each value.
marks= 45
Percentage = 44.66
clgName = "BVCOERI"
isItTrue = True

print("Int Data type Variable :-",marks)
print("Float data type variable :-",Percentage)
print("String Data type Variable :-",clgName)
print("boolean data type variable :-",isItTrue)


# 9. Print the data type of each variable using the type() function.
print(type(marks))
print(type(Percentage))
print(type(clgName))
print(type(isItTrue))


# 10. Create a variable containing a mobile number and check its data type.
mobileNumber = 8459465589
print("Mobile Number is :- ",mobileNumber)
print(type(mobileNumber))


# 11. Create product = &#39;Laptop&#39;, price = 999.50 and quantity = 2. Print the values and data types.
product = "Laptop"
price = 999.50
quantity = 2

print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)

print("Product Data Type:", type(product))
print("Price Data Type:", type(price))
print("Quantity Data Type:", type(quantity))


# 12. Convert an integer into a float and print the result.
number = 100

result = float(number)

print("Original Number:", number)
print("Converted Number:", result)
print("Data Type:", type(result))



number = 45.75

result = int(number)

print("Original Number:", number)
print("Converted Number:", result)
print("Data Type:", type(result))

# 14. Convert an integer into a string and print the result.
number = 500

result = str(number)

print("Original Number:", number)
print("Converted Number:", result)
print("Data Type:", type(result))



# LEVEL 3: INPUT &amp; OPERATORS
# 15. Accept the user&#39;s name using input() and print a welcome message.
name = input("Enter your name: ")

print("Welcome", name)


# 16. Accept two numbers and display their addition, subtraction, multiplication and division.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division is not possible")


# 17. Accept the length and breadth of a rectangle and calculate its area.
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth

print("Area of Rectangle:", area)


# 18. Accept the price of a product and its quantity. Calculate the total bill.
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total_bill = price * quantity

print("Total Bill:", total_bill)


# 19. Accept marks in five subjects and calculate the total and percentage.
subject1 = float(input("Enter subject 1 marks: "))
subject2 = float(input("Enter subject 2 marks: "))
subject3 = float(input("Enter subject 3 marks: "))
subject4 = float(input("Enter subject 4 marks: "))
subject5 = float(input("Enter subject 5 marks: "))

total = subject1 + subject2 + subject3 + subject4 + subject5

percentage = (total / 500) * 100

print("Total Marks:", total)
print("Percentage:", percentage, "%")



# LEVEL 4: BASIC CONDITIONS
# 20. Check whether a number is positive or negative.
number = float(input("Enter a number: "))

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# 21. Check whether a number is even or odd.
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 22. Accept a person&#39;s age and check whether they are eligible to vote (18 or above).
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible for Voting")
else:
    print("Not Eligible for Voting")


# 23. Find the largest between two numbers.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print("Largest Number:", num1)
elif num2 > num1:
    print("Largest Number:", num2)
else:
    print("Both numbers are equal")


# 24. Accept a student&#39;s marks and print Pass if marks are 35 or above; otherwise print Fail.
marks = float(input("Enter student marks: "))

if marks >= 35:
    print("Pass")
else:
    print("Fail")



# BONUS: MINI PROJECTS
# 25. Student Information System: Accept a student&#39;s name, age, roll number and marks, then display the details.
name = input("Enter student name: ")
age = int(input("Enter student age: "))
roll_no = int(input("Enter roll number: "))
marks = float(input("Enter student marks: "))

print("\n----- Student Information -----")

print("Student Name:", name)
print("Age:", age)
print("Roll Number:", roll_no)
print("Marks:", marks)


# 26. Simple Calculator: Accept two numbers and an operator (+, -, * or /) and perform the calculation.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Addition:", num1 + num2)

elif operator == "-":
    print("Subtraction:", num1 - num2)

elif operator == "*":
    print("Multiplication:", num1 * num2)

elif operator == "/":
    if num2 != 0:
        print("Division:", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid Operator")



# 27. Shopping Bill: Accept a product name, price and quantity, then display the total bill.
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("\n----- Shopping Bill -----")

print("Product Name:", product_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total Amount:", total)


# 28. Employee Salary: Accept basic salary and calculate total salary after adding allowances. Choose and state the
# allowance values.
basic_salary = float(input("Enter basic salary: "))

hra = basic_salary * 20 / 100
da = basic_salary * 10 / 100
ta = 1500

total_salary = basic_salary + hra + da + ta

print("\n----- Employee Salary -----")

print("Basic Salary:", basic_salary)
print("HRA:", hra)
print("DA:", da)
print("TA:", ta)
print("Total Salary:", total_salary)


# 29. Temperature Converter: Accept temperature in Celsius and convert it into Fahrenheit using F = (C × 9/5) + 32.
celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Temperature in Celsius:", celsius)
print("Temperature in Fahrenheit:", fahrenheit)

