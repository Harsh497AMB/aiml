age = int(input("enter age:"))

if age >= 18 and age <= 100:
    print("you can vote")
elif age >= 100:
    print("just die bro")
elif age <0:
    print("invalid age")
else:
    print("you cant vote")


# LOGICAL OPERATORS(or and not)
# CONDITIONAL OPREATORS

num = 5
a = 6
b = 4
print("positive" if num > 0 else "Negative")
max_num = a if a>b else b
print(max_num)