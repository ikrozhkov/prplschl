class BankAccount:

    accountsTotal = 0

    def __init__(self, owner: str, number: str | int, balance: int = 0):
        if not owner:
            raise ValueError("owner should not be empty")
        if not number:
            raise ValueError("number should not be empty")
        if balance < 0:
            raise ValueError("balance could not be negative number")

        self.owner = owner
        self.number = number
        self.balance = balance

        BankAccount.accountsTotal += 1

    def deposit(self, amount: int):
        self.balance += amount

    def withdraw(self, amount: int):
        if self.balance - amount < 0:
            raise ValueError("balance could not be negative number")
        self.balance -= amount

    def transferto(self, otheraccount: "BankAccount", amount: int):
        if self.balance - amount < 0:
            raise ValueError("source balance could not be negative number")
        self.withdraw(amount)
        otheraccount.deposit(amount)

    def info(self):
        return f"Account owner: {self.owner}, number: {self.number}, current balance: {self.balance}"
    
    @classmethod
    def getaccountscreated(cls):
        return cls.accountsTotal

