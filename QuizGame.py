print("Welcome To Quiz Game : ")

playing = input("Do You Want To Play Quiz ? ")
score=0


if playing != "yes":
    quit()


print("Okay ! Let's Play Together : ")

answer = input("What Does You Mean By CPU ? ")
if answer==("central processing unit "):
    print("Correct ! ")
    score +=1
else:
    print("Oops ! Please Write Correct Answer .")    



answer = input("What Are Vowels ? ")
if answer==("a e i o u"):
    print("Correct ! ")
    score +=1
else:
    print("Oops ! Please Write Correct Answer .")    


answer = input("What Is Stands For RAM ? ")
if answer==("random access memory"):
    print("Correct ! ")
    score +=1
else:
    print("Oops ! Please Write Correct Answer .")  


answer = input("What Is GPU ? ")
if answer==("graphic processing unit"):
    print("Correct ! ")
    score +=1
else:
    print("Oops ! Please Write Correct Answer .")  


print("You Got " +  str(score)  + " Question Correct . Thank You :) ")    
print("\n You Got " + str((score / 4 ) * 100) + "%") 


print("\n \n Thansks For Playing This Quize With Me :) ")




