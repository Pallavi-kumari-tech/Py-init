# a = "PALLAVI"
# b = "JAISWAL"

# c = "My name is {} {}". format(a,b)

# print(a)
# print(b)

# x = input("Enter Your Name: ")
# print("Hello, "+ x +"! Welcome to the program.")
# #I AM NEW

# A = "Tony"
# B = "Stark"
# age = 53
# height = 1.85
# y = input("Enter your name: ")
# print(y + "'s" ,"age =", age)
# print(y + "'s","height", height)

# e = input("Enter your age: ")
# new_e = int(e) + 5
# print("Your age after 5 years will be:", new_e)

# a = int(input("A = "))
# b = int(input ("B = "))
# if a > b: print("You have entered A greater than B") 
# else : print("You have entered B greater than A")
# print(A.find('T'))

# a = float(input("Price of product 1: "))
# b = float(input("Price of product 2: "))
# c = float(input("Price of product 3: "))

# sum = float((a) + (b) + (c))
# avg = (sum) / 3
# print("Total Bill Amount: ", sum)
# print("Total Avg Amount: ", avg)

# name = "Superhero"
# print("S" in name[2:5])
# print(name.upper())

# x = 100
# x -= 1
# print(x)

# print(3 > 2)

# age = 1234
# if age > 18:
#     print("Adult")

# a = float(input("Enter a number: "))
# c = input("Enter the operation sign(+ , -, *, /, %, **): ")
# b = float(input("Enter another number: "))

# if c == "+":
#     print(a + b)
# elif c == "-": 
#     print(a - b)
# elif c == "*":
#     print(a * b)
# elif c == "/":
#     print(a / b)
# elif c == "%":
#     print(a % b)
# elif c == "**":
#     print(a ** b)
# else:
#     print("Invalid operation sign. Please use one of the following: +, -, *, /, %, **.")

# for i in range(1, 11):
#     print(i, end = " ")

# i = 0
# while i <= 10:
#     print("I hate frootie")
#     i += 1

# print("End of loop")

# i = 10
# while i > 0:
#     print(i * '*')
#     i += -1

# a = range(1, 11)
# for i in a:
#     print(i * '*')

# i = 1
# while i <= 50:
#     if i % 3 == 0:
#         print(i)
#     i += 1

#     for i in range(1, 51):
#         if i % 3 == 0:
#             print(i)
#         i += 1

# for i in range(1, 6):
#     if i == 3:
#         continue 
#     print(i, end=" ")


# age = 2
# if age < 18:
#     pass
# else:
#     print("You are an adult.")

# score = 100

# if score > 90:
#   pass  # This is excellent
# print("Score processed")

# day = 4
# match day:
#   case 1:
#     print("Monday")
#   case 2:
#     print("Tuesday")
#   case 3:
#     print("Wednesday")
#   case 4:
#     print("Thursday")
#   case 5:
#     print("Friday")
#   case 6:
#     print("Saturday")
#   case 7:
#     print("Sunday")

# i = 1
# while i < 6:
#   print(i)
#   if (i == 3):
#     break
#   i += 1

# def add_numbers(a):
#     print("Hello, I Hate ", a)

# add_numbers("Frootie")  

# def a(*p):
#     print("The youngest child of the family is " + p[0])

# a("aalu", "chalu")

# def a(a, b, c):
#     print((a+b+c)/3)
#     return (a+b+c)/3

# print(a(1, 2, 3))

# def a(b):
#    print(len(b))

# a(["A", "B", "C", "D", "E", "F", "G"])

# def a(b):
#    for x in b:
#       print(x, end = " ")

# a(["A", "B", "C", "D", "E", "F", "G"])

# def a(b):
#    for i in range(1, b+1):
#      print(i)
#      i *= 1

# a(10)

# MOSTTTTTTTTTTTTT IMPORTANTTTTTTTTTTTTTT
# def a(b):
#     c = 1
#     for i in range(1, b + 1):
#         c *= i
#     print(c)
#     return c

# a(5)

# def a(b):
#     c = b * 94.94
#     print(b, "INR =", c, "USD")

# a(1)

# def a(b):
#     while b > 0:
#         print(b, end = " ")
#         b -= 1

# a(10)

# def a(b):
#     if(b == 0):
#         return 
#     print(b, end = " ")
#     a(b - 1)

# a(10)

# def a(b):
#     if b == 0:
#         return
#     print(b)
#     a(b - 1)
#     print(b)
  
# a(3)

# def a(b, c, ):
#     print( b + c)

# a(12, 13)

# def b(*args):
#     sum = 0
#     for i in args:
#         sum += i
#     print("Sum of all numbers:", sum)

# b(1, 2, 3, 4, 5)

# def c(**kwargs):
#     print(kwargs)
#     for key, value in kwargs.items():
#         print(key, ":", value)  

# c(name="Pallavi", age=20, city="Mumbai")

# def test(*args):
#     print(type(args))

# test(1, 2, 3)

# def func(a, *args, **kwargs):
#     print(a)
#     print(args)
#     print(kwargs)

# func(10, 20, 30, name="John", age=25)

# def calculate_sum(*args):
#     total = 0
#     for num in args:
#         total += num
#     print("The sum of the numbers is:", total)
#     return total

# print(calculate_sum(10, 20, 30))
# # Output: 60

#USER DEFINED DOCUMENTATION
# def A(a, b):
    # """
    # This function takes two arguments and returns their sum.
    
    # Args:
    #     a (int): The first number.
#         b (int): The second number.
    
#     Returns:
#         int: The sum of a and b.
#     """
#     c = a + b
#     print("The sum of", a, "and", b, "is:", c)
#     return c

# help(A)  

# #DIFFERENCE BETWEEN ARRAY AND LIST
# # An array is a collection of elements of the same data type, while a list can contain elements of different data types. Arrays are more efficient for numerical computations, while lists are more flexible and can hold a variety of data types.  

# a = 1
# b = 1
# c = 1

# if (a == b == c):
#     print("All equal")
# elif ((a == b) ^ (b == c) ^ (a == c)):
#     print("Two equal")
# else: 
#     print("All different")

vehicle_type = (input("Enter a vehice_type: "))
Hours = int(input("Enter hours: "))
if vehicle_type == "car":
   if Hours <= 2:
       print("rupees", Hours * 40 )
   elif Hours <= 3:
       print("rupees", Hours * 30 )
   else :
       print("rupees", Hours * 20 )
else: 
    if Hours <= 2:
        print("rupees", Hours * 20 )
    elif Hours <= 3:
        print("rupees", Hours * 15 )
    else :
        print("rupees", Hours * 10 )