# expence tacker project
expenseslist = [ ]# list of expences in form of dictionary
print("Welcome to Expense Tracker: Kharcha kam kiya kro")

while True:
    print("====MENU===")
    print("1.Add Expense")
    print("2. View All Expences")
    print("3.View Total khrcha")
    print("4.Exit")

    choice = int(input("Please Enter your Choice:"))
#add expense
    if(choice ==1):
        date= input("Enter the date:")
        Category = input("Which category?(food,travel,makeup,Books):")
        description = input("Aur detail dedo:")
        amount = float(input("Enter the amount:"))

        expense={
            "date":date,
            "category":Category,
            "description":description,
            "amount":amount
        }

        expenseslist.append(expense)
        print("\n DONE Bro.Expense is added successfully ")
   
# 2.view all expenses
    elif(choice ==2):
        if(len(expenseslist)==0):
            print("No Expenses Added.Jao Phele Kharcha Kro.")
        else:
            print("====This Is Your Expeses====")
            count = 1
            for eachkharcha in expenseslist:
                print(f"kharcha number{count} ==> {eachkharcha["date"]},{eachkharcha["category"]},{eachkharcha["description"]},{eachkharcha["amount"]}")
#3. view total spending.
    elif(choice ==3):
        Total = 0
        for eachkharcha in expenseslist:
            total = Total *eachkharcha["amount"]

        print("\n Total kharcha=",Total)
#4.Exit
    elif(choice ==4):
        print("Thank you for use over system")
        break
    else:
        print("Invalid choice Try Again")
