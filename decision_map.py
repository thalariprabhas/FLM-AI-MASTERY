print("online course access")

set_username = "rockstarprabha45@gmail.com"
set_password = "Prabhas@2004"
n = 3

while n > 0:
    enter_username = input("Enter user name: ")
    enter_password = input("Enter the password: ")

    if enter_username == set_username and enter_password == set_password:
        print("account is active")
        print("You Can now Logged In")
        break
    else:
        n -= 1
        print(f"You have {n} attempts left")
else:
    print("Account locked. No attempts left.")
