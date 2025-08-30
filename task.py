#print("Welcome to the Band name generator")
#city = input("Which city did you grow up in?")
#state = input("Which state did you grow up in?")
#print("Your band name could be: " + city + " " + state)
from shutil import which

#subscripting
#print("Ishaan"[0])
#print("Ishaan"[4])
#print("Ishaan"[-1])

#print("123" + "345") #Concatenation

#Integer = whole number
#print(123 + 345)
#print(123_345_567)

#Float = Floating point numbers
#print(3.1445)

#Boolean
#print(True)
#print(False)

#Type error , type checking and Type conversion
#len("Hello")

#print(type("Hello"))
#print(type("123"))

#For printing 4 types of Data types which are float, int, string, Boolean

#print(type("Ishaan"))
#print(type(4659))
#print(type(3.1345))
#print(type(True))

#print(int("123") + int("456"))

#Ques: print("Number of letters in your name:" + len(input("Enter your name")))
#name_of_the_user = input("Enter your name: ")
#length_of_name = len(name_of_the_user)

#type conversion
#print(type("Number of letters in your name: " ))
#print(type(length_of_name))

#print("Number of letters in your name: " + str(length_of_name))

#print("My age: " + str(12))
#print(123 + 456)
#print(7 - 3)
#print(3 * 2)
#print(type(6 / 3))
#print (6 // 3)
#print(5 // 3)
#print(2**2)

#print (3*3+3/3-3) #PEMDAS=> Paranthesis, Exponenets, Multiplication, Division, Addition, Subtraction

#print(9+3*5)

#bmi = 84/1.65**2
#print(bmi)

#print(int(bmi))
#print(round(bmi)) #The round() function gives the output to the nearest number of the existing Decimal number
#print(round(bmi, 2 )) #in case we want to round it of to the two decimal places

#Number manipulation and F strings in python

#score = 0
#Use  scores a point
#score+= 1 #or score = score + 1
#print(score)

#f strings


#score = 0
#height = 1.0
#is_winning = True
#concept of F strings
#print(f"Your score is = {score}, your height is {height}. You are winning is {is_winning}")

# Project : Tip Calculator
#print(150 * 0.12 + 150)

#print("Welcome to the tip Calculator")
#bill = float(input("What was the total bill? $"))
#tip = int(input("What percentage tip would you like to give? 10 12 15"))
#people = int(input("How many people to split the bill? "))
#bill_with_tip = tip / 100 * bill + bill
#print(bill_with_tip)
#tip_as_percent = tip / 100
#print(tip_as_percent)
#total_tip_amount = bill * tip_as_percent
#total_bill = bill + bill_with_tip
#bill_per_person = total_bill / people
#print(bill_per_person)
#final_amount = round(bill_per_person, 2)
#trying to use f strings here

#print(f"Each person should pay ${final_amount}")
#print(f"Total bill is ${total_bill}")
#print(f"Total tip amount is ${total_tip_amount}")
#print(f"The tip as percent is ${tip_as_percent}")

#Control flow with if / else and Conditional Operators

#print ("Welcome to the roller coaster")
#height = int(input("What is your height in cm?"))

#if height == 100:
   # print("You can ride the roller")
#else:
 #   print("Sorry, you have to grow taller before you can ride")

 #To Check whether the number is even or odd

#num = int(input("Whether the number is even or odd"))
#if num % 2 == 0:
 #   print("The number is even")
#else:
 #   print("The number is odd")
#Conditional blocks statements

#num = int(input("Whether the number is even or odd?"))
#if num % 2 == 1:
 #   print("The number is odd")
#else:
 #   print("The number is even")


print("Welcome to Indian Railways")
height = int(input("What is your height in centimetres?"))

if height>=120:
    print("You can ride on the train")
    age = int(input("What is your age?"))
    if age <= 18:
        bill = 7
        print("Please pay $7")
    else:
        bill = 12
        print("Please pay $90")
    wants_photo = input("Do you want to have a photo take? Type y for Yes and n for No.")
    if wants_photo == "y":
        bill += 3
        print(f"Your bill is ${bill}")
    else:
        print("You can't ride on")

#Pizza order app:

#print("Welcome to Python pizza deliveries!")
#size = int(input("What size do you want? S, M or L:"))
#pepperoni = int(input("How many pepperoni?"))
#extra_cheese = int(input("How many extra cheese?"))

#todo: work out how much they need to pay based on their size choice.
#todo: work out how much to add to their bill based on their pepperoni choice
#todo: work out their final amount based on whether if they want extra chesse!
#todo: work out how much they need to pay based on their size choice

size = input("What size do you want? S, M or L")
bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill +=25
else:
    print("You typed the wrong inputs.")

#todo: work out how much to add to their bill based on their pepperoni choice
pepperoni = int(input("How many pepperoni?"))
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

#todo: work out their final amount based on whether they want extra cheese

extra_cheese = int(input("How many extra cheese?"))
if extra_cheese == "Y":
    bill += 1
print(f"Your bill is ${bill}.")










