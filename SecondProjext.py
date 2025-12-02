# Expense Tracker .

expensesList =[]

print("Welcome To Expense Tracker :-   Kharcha Kam Karo Pese Jada Kamao")

while True:
    print("===MENU===")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. View Total Kharcha")
    print("4. Exit")

    
    Choice = int(input("Please Enter Your Choice:"))



# 1. Add expense

    if(Choice==1):   
        date = input("Enter The Date : ")
        category = input("Enter The Category (Food , Travel , Dress , Makeup) :")
        description = input("Share In Detail : ")
        amount = float(input("Enter The Total Amount : "))

        expense={
            "Date" : date,
            "Category" : category,
            "Description" : description,
            "Amount" : amount
        }
       
       
        expensesList.append(expense)
        print(" \n Expense Is Added Successfully  : " ,expensesList)


 # 2. view all expense .
    
    elif(Choice==2):
      if(len(expensesList)==0):
        print("No Expenses Added  Go And Spend Money First :")    

      else:
        print("=====Your All Expenses====")
        count = 1
        for EachSpend in expensesList:
            print(f"EachSpend Number{count} -> {EachSpend ["Date"]} , {EachSpend ["Category"]}  , {EachSpend["Description"] , {EachSpend["Amount"]}}")
            count = count+1

#  3. View Total Expenses .
   

    elif (Choice==3):
        total =0
        for EachSpend in expensesList:
            total = total + EachSpend["Amount"]

            print("\n Total Spend = " , total)

# 4. Exit

    elif(Choice==4):
        print("Thank Youuuu!!!")
        break

    else:
       print("Invalid Choice Please Try Again !!!!!! .")

            

     
