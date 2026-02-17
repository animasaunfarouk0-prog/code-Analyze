#name="Farouk"
#age= 17
#height= 1.7
#print("My name is: "+name, "I am "+str(age), "years old", "My height is: "+str(height), "meters")
#print(f"My name is {name}. I am {age} years old. My height is {height} meters")


age=17
if age >= 17:
    print("You are an adult")







   #combining Attributes and Methods

class BankAccount:
    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"Deposited ${amount}. New balance: ${self.balance} ")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount

            print(f"Withdraw ${amount}. New balance: ${self.balance} ")
        else:
            print("Insufficient funds!")

# create account
account = BankAccount()
account.balance = 10000
account.deposit = 5000
account.withdraw = 3000
account.wiithdraw = 11000
