class BankAccount:
    def __init__(self, balance: int):
        self.__balance = balance
    
    # TODO: Add getter method for balance
    def get_balance(self) -> int:
        return self.__balance

    # TODO: Add setter method for balance
    def set_balance(self, value) -> None:
        if (value < 0):
            print("Cannot set negative balance!")
            return

        self.__balance = value




# Don't modify the code below this line
account = BankAccount(1000)
print(account.get_balance())
account.set_balance(-100)
print(account.get_balance())
account.set_balance(100)
print(account.get_balance())
account.set_balance(0)
print(account.get_balance())
