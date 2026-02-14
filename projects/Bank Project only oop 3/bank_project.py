class Bank:
    def __init__(self, acc, name, __balance = 1000):
        self.acc = acc
        self.name = name
        self.__balance = __balance
    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print("successfully deposited")
    def withdraw(self, amount):
        if amount<= self.__balance:
            self.__balance = self.__balance - amount
            print(f"withdraw amount is {amount} and current balance is {self.__balance}")
        else:
            print("insufficent balance")
    def final_balance(self):
        return self.__balance

ahnaf_acc = Bank("054","Ahnaf")
ahnaf_acc.deposit(5000)
ahnaf_acc.withdraw(2000)
print(ahnaf_acc.final_balance())
print(ahnaf_acc.name)
print(ahnaf_acc.acc)
#print(ahnaf_acc.__balance) cannot run because it is protected variable