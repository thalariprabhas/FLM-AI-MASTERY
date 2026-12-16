import requests
#Voting eligibility check first programme
age=18
if age>=18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")
#Prime number check second programme
num=int(input("Enter a number: "))
if num>1:
    for i in range(2,num):
        if (num%i)==0:
            print(num,"is not a prime number")
            break
    else:
        print(num,"is a prime number")
