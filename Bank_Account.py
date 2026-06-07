class BankAccount:
    def __init__(self,account_number,owner_name,balance,date_opened):

        self.account_number=account_number
        self.owner_name=owner_name
        self.balance=balance
        self.date_opened=date_opened
        self.is_closed=False

    def deposit(self,amount):
        if self.is_closed:
            print("Account is closed. Cannot deposit.")
            return

        self.balance+=amount
        print(f"Deposited {amount} - New balance: {self.balance}")

    def withdraw(self, amount):
        if self.is_closed:
            print("Account is closed. Cannot withdraw.")
            return

        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount} - New balance: {self.balance}")
        else:
            print("Insufficient funds.")

    def check_balance(self):
        print(f"Current balance: {self.balance}")

    def display_info(self):
        print("\n----- Account Information -----")
        print(f"Account Number: {self.account_number}")
        print(f"Owner Name: {self.owner_name}")
        print(f"Balance: {self.balance}")
        print(f"Date Opened: {self.date_opened}")
        print(f"Closed: {self.is_closed}")

    def close_account(self):
        self.is_closed = True
        print(f"Account {self.account_number} has been closed.")


account1 = BankAccount("1001", "Elyas", 5000, "2025-01-10")
account2 = BankAccount("1002", "Alex", 3000, "2025-02-15")

account1.display_info()
account1.deposit(1000)
account1.withdraw(2000)
account1.check_balance()
account1.close_account()


account2.display_info()
account2.deposit(500)
account2.withdraw(1000)
account2.check_balance()
account2.close_account()
