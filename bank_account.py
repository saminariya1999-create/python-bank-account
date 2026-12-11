class Account():  

    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount1):
        
        if amount1 <= 0:
            print("invalide  charge")
        
        else:
            self.balance += amount1
            print("your balance is ",self.balance)
        return self.balance


    def withdraw(self,amount2):
       
        if amount2 > self.balance:
            print("invalid charge ")
        elif amount2 <= 0:
            print("you cannot withdraw negative ")
        else:
            self.balance -= amount2
            print("your balance is ",self.balance)

        return self.balance



owner1=input("enter the owner name:....")
while True:

    check_balance=int(input("enter your first balance:...."))
    if check_balance<=0:
        print("Initial balance must be greater than zero.")
    else:
        acct1 = Account(owner1,check_balance)
        print(acct1.owner,acct1.balance)
        break


amount1=int(input(("Enter deposit amount: "))) 
print(acct1.deposit(amount1))


amount2=int(input("enter your witdraw amount:...."))
print(acct1.withdraw(amount2))


