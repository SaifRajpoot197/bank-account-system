import json

print("=======Welcome=======")

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show(self):
        print("Name:", self.name)
        print("Balance:", self.balance)

    def save(self):
        data = {"name": self.name, "balance": self.balance}
        with open("Save.json", "w") as file:
            json.dump(data, file)
        print("Saved!")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance = self.balance - amount
            print(f"You withdrew {amount}$")
            print(f"Now you have {self.balance}$")
            self.save()  # Withdraw ke baad save!

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"You deposited {amount}$")
        print(f"Now you have {self.balance}$")
        self.save()  # Deposit ke baad save!

b = BankAccount("Jason", 5000)
b.show()

pin = int(input("Enter a Pin: "))
if pin == 1234:
    print("What do you want?")
    print("1. Withdraw money")
    print("2. Deposit money")
    print("3.Exit")
    choice = int(input("Enter your choice (1-2): "))

    if choice == 1:
        w = int(input("How much money do you want to withdraw? "))
        b.withdraw(w)
    elif choice == 2:
        d = int(input("How much do you want to deposit? "))
        b.deposit(d)
    elif choice == 3:
        print("Exit")
    else:
        print("Invalid choice")
else:
    print("Wrong pin, Please Try Again.")