rent = int(input("Enter the rent of your flat = "))
food = int(input("Enter the amount which you spend in food ordering ="))
electricity_bill = int(input("Enter your this month bill = "))
Charge_per_unit = int(input("Enter the per unit charge = "))
person = int(input("Enter the your roomates number ="))

total_bill = electricity_bill * Charge_per_unit

Output = (rent + food + total_bill) / person

print("Total amount of each person = " , Output)