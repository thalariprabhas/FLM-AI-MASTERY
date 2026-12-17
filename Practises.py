import requests
#Challenge 1
User_Name=input("Enter your name: ")
User_age=input("Enter your age: ")  
user_city=input("Enter your city: ")
user_qualification=input("Enter your qualification: ")
print("--------Personal Information--------")
print("Name:", User_Name)
print("Age:", User_age)
print("City:", user_city)
print("Qualification:", user_qualification)
print("------------------------------------")

#challenge 2
import datetime
user_birth_year=int(input())
Current_year=datetime.datetime.now().year
print(Current_year)
Age=Current_year-user_birth_year
print("Age: ",Age)