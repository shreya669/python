import random

MyList = ["Rock" , "Paper" , "Scissor"]
User = input("What you want to choose ? Rock , Paper , Scissor = ")
Computer = random.choice(MyList)

print(f"User choice = {User} , Computer choice = {Computer}")

if User == Computer:
    print("Oop's Match Is Tie !!!")

elif User == "Rock":
    if Computer == "Paper":
        print("Ohoooo! Computer Wins.")
    else :
        print("Ohhoo! User Wins.")


elif User == "Paper":
    if Computer == "Scissor":
        print("Ohhhooo! Computer Wins.")

    else:
        print("Ohhooo! USer Wins.")    

elif User=="Scissor":
    if Computer == "Paper":
        print("Ohhooo! Computer Wins.")

    else:
        print("Ohooooo!! User Wins.")            
    








