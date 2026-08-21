#student pass or fail
marks = int(input("Enter marks: "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")

#check positive or negative
num = int(input("Enter a number: "))
if num >= 0:
    print("Positive")
else:
    print("Negative")

#dicount
amount = int(input("Enter purchase amount: "))
if amount >= 5000:
    print("Eligible for discount")
else:
    print("Not eligible for discount")

#postive,negative or zero
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

#marks
mark1 = int(input("Enter marks in Subject 1: "))
mark2 = int(input("Enter marks in Subject 2: "))
mark3 = int(input("Enter marks in Subject 3: "))

total = mark1 + mark2 + mark3
average = total / 3

print("Total:", total)
print("Average:", average)

if average >= 90:
    print("Excellent")
elif average >= 75:
    print("Very Good")
elif average >= 50:
    print("Good")
elif average >= 40:
    print("Pass")
else:
    print("Fail")

#display day based on number
day = int(input("Enter day number: "))

if day == 1:
    print("Sunday")
elif day == 2:
    print("Monday")
elif day == 3:
    print("Tuesday")
elif day == 4:
    print("Wednesday")
elif day == 5:
    print("Thursday")
elif day == 6:
    print("Friday")
elif day == 7:
    print("Saturday")
else:
    print("Invalid day number")
