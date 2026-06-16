class BankAccount:
    def __init__(self):
        self.__balance=10000

    def deposit(self, amount):
        self.__balance += amount
        print("deposit successfully")
        print("New Balance= ", self.__balance)
    
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient Balance")

        else:
            self.__balance -= amount
            print("Amount Withdraw")

    def get_balance(self):
        print("Balance = " , self.__balance )

ac1=BankAccount()
ac2=BankAccount()

print("Account 1")
ac1.deposit(5000)
ac1.withdraw(2000)
ac1.get_balance()

print("Account 2")
ac2.deposit(2000)
ac2.withdraw(5000)
ac2.get_balance()

