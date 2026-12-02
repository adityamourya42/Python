marks = int(input("Enter your marks = "))
if marks >= 90 and marks <= 100:
    print("Your grade is A+")
elif marks >= 75 and marks <=89:
    print("Your grade is A")
elif marks >= 60 and marks <= 74:
    print("Your grade is B")
elif marks >= 50 and marks <= 59:
    print("Your grade is C")
elif marks >= 0 and marks <= 49:
    print("Failed")
else:
    print("Please enter correct marks")