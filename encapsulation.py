class BankAccount:

    def __init__(self, initialBalance):
        self.__balance = initialBalance

    def getBalance(self):
        return self.__balance


account1 = BankAccount(10000)

print(account1.getBalance())

# print(account1.__balance)   # Error because balance is private