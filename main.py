import csv

FILE = "expenses.csv"

while True:

    print("\n=== FinTrack Expense Tracker ===")
    print("1 Add Expense")
    print("2 View Expenses")
    print("3 Show Total Spending")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        amount = input("Enter amount: ")
        category = input("Enter category: ")

        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([amount, category])

        print("Expense added successfully")

    elif choice == "2":

        with open(FILE, "r") as f:
            reader = csv.reader(f)

            print("\nAmount | Category")
            print("------------------")

            for row in reader:
                print(row[0], "|", row[1])

    elif choice == "3":

        total = 0

        with open(FILE, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                total += float(row[0])

        print("Total Spending:", total)

    elif choice == "4":
        break