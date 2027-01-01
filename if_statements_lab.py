#Part1
age=20
if age >= 18:
    print("Adult user")
    print()
    
    
#Part2
temperature = 34
if temperature > 30:
    print("It's hot!")
else:
    print("Nice weather")

#Part3
score = 86
if score > 90:
    print("Excellent!")
elif score > 80:
    print("Good job!")
elif score > 70:
    print("Keep it up!")
else:
    print("F Need improvement!")
    
    
    
#Part4
age = 25
has_license = True
weekend = False
holiday = True
raining = False

# AND operator
can_drive = age >= 18 and has_license
print("Can drive:", can_drive)

# OR operator
day_off = weekend or holiday
print("Is it a day off:", day_off)

# NOT operator
suitable_to_go_outside = not raining
print("Suitable to go outside:", suitable_to_go_outside)


#Part5
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")

#Part6
x = 10
if x > 5:
    print("Big")
if x == 5:
    print("Five")
if True:
    print("Hello")
    
