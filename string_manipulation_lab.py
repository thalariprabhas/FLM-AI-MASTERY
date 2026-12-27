first_name="Prabhas"
last_name="Thalari"
age=22

full_name=first_name+" "+last_name
print(f"Hello My name is {full_name} Good Morning")
print(f"Hello my name is {full_name} i am {age} years old")

separator="_" * 30
print(separator)

course_name="python programming for ai"
print(course_name.upper()) #converting to upper case
print(course_name.lower()) #converting to lower case
print(course_name.title()) #converting to title case


messy_name="  Python Learner  "
price="$20.99"
messy_name=messy_name.strip() #removing leading and trailing spaces
price=price.strip("$")#removing leading and trailing $ sign
print(messy_name)
print(price)

message="I love learning Python programming"
if "Python" in message:

    print(message.startswith("I"))
    print(message.endswith("Python"))
    print(message.find("Python")) #it was retruning the index of the word Python in the message
    print(message.count("Python"))  # it was returning the count of Python word in the message how many times occurs
print(message)
new_message=message.replace("Python","AI") #it was replacing the word Python with AI
print(new_message)


#Part 7 — Fix two common string mistakes
name="Prabhas"
message_without_f="Hello {name}" # These first one was not insert the value of name because it was taking them as string we had writtenned like it
print(message_without_f) 
print(f"Hello {name}") # This second one was correct because we had used f before the string so it was taking the value of name and inserting it in the string

 #Mistake b
message="It's Python"
print(message)

#Part 8 — Mini cleanup challenge
raw_text = "   welcome to python programming with python   "
clean_text = raw_text.strip()
clean_text = clean_text.title()
clean_text = clean_text.replace("Python", "AI")
print(clean_text)

"""## Short check

Answer briefly:

1. What is the difference between concatenation with `+` and an f-string?
A.The term only cancatenate with same type of data and the f string can do any type of data it will dont raise any error
2. What does `.strip()` remove by default?
A.The .strip() method that removes leading spaces by default and trailing spaces from a string. It can also remove specified characters if provided as an argument.
3. What is the difference between `.find()` and `.count()`?
A.The ,find() return the index of the given substring and the count return the number of times that string occurs in a string.
4. Does `.replace()` change the original string variable automatically, or does it return a new string value?
A.No the replace() method does not change the original string variable automatically."""


