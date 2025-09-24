class Account:
    def __init__ (self,name,balance):
        self.name = name
        self.balance = balance

    def get_name (self):
        return self.name

    def set_name (self, name):
        self.name = name

    def get_balance (self):
        return self.balance

    def set_balance (self, balance):
        if balance > 0.0:
            self.balance = balance
        else:
            raise ValueError("Balance must be positive")

    def deposit (self, amount):
        if amount < 0.0:
            raise ValueError("Deposit amount must be positive")
        else:
            self.balance += amount
        return self.balance


    def withdraw (self, amount):
        if amount < 0.0:
            raise ValueError("Withdraw amount must be positive")
        elif amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance
