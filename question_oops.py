# Q5. Bank Account System (All Four Pillars)

# Design a small system with:

# An abstract Account class with an abstract method calculate_interest() (abstraction)
# A private __balance that changes only through deposit(amount) and withdraw(amount), with validation and no balance getter (encapsulation)
# SavingsAccount and CurrentAccount subclasses with different interest and minimum-balance rules (inheritance)

# A function monthly_report(accounts) that loops through mixed account types, prints each one's interest and calls print_statement() (polymorphism)

# Here print_statement() displays the balance without returning it, and subclasses can override it.

# from abc import ABC, abstractmethod

# # ABSTRACTION METHOD 

# class Interest(ABC):
#     @abstractmethod
#     def calculate_interest(self):
#         pass

# class BankAccount():

# # ENCAPSULATION METHOD

#     def __init__(self,balance):
#         self.__balance = balance

#     def calculate_interest(self , t):
#         ans = self.__balance * 7 * t
#         return ans

#     def deposit(self , amount):
#         ans = self.__balance + amount
#         return ans

#     def withdraw(self,amount):
#         ans = self.__balance - amount
#         return ans

# class SavingAccount():

#     def minimum_balance(self):
#         ans = self.minimum_balance 
#         if ans <= 1000:
#             return ans
        
#     def deposit

from abc import ABC, abstractmethod


class Account(ABC):

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Invalid deposit")

    def withdraw(self, amount):
        if amount > 0 and self.__balance - amount >= self.min_balance:
            self.__balance -= amount
        else:
            print("Withdrawal not allowed")

    def show_balance(self):
        print("Balance:", self.__balance)

    def get_balance(self):
        return self.__balance

    @abstractmethod
    def calculate_interest(self):
        pass


class SavingsAccount(Account):

    min_balance = 500

    def calculate_interest(self):
        return self.get_balance() * 0.04


class CurrentAccount(Account):

    min_balance = -1000

    def calculate_interest(self):
        return self.get_balance() * 0.01


def monthly_report(accounts):

    for account in accounts:
        print("Interest:", account.calculate_interest())
        account.show_balance()


# Objects

s = SavingsAccount("Asha", 2000)
c = CurrentAccount("Ravi", 1000)

s.deposit(500)
s.withdraw(2200)

c.withdraw(1800)

monthly_report([s, c])