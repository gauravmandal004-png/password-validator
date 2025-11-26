def passs():
    while True:
           password = input("Enter your Password: ")
           if len(password) < 8 or len(password) > 20:
            print("Password too short")

           elif not any (char.isdigit() for char in password):
               print("Your password must contain a number.  ")
               
               
           elif not any (char.isupper() for char in password):
               print("Your password must contain one uppercase")
           
           elif not any (char.islower() for char in password):
               print("Your password must contain one lowecase")

           elif not any (char in "+-!@#$%^&*" for char in password):
               print("Your password must contain one special character")
        
           else:
               break

    while True:
        trying = (input("Please confirm your password : "))
        if trying == password:
            print("Your password is created.....")
            return password
        else :
            print("Password doesnot matches")

password1 = passs()
