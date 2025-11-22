class account:
    def __init__(self,uuid,accountno):
        self.uuid=uuid
        self.accountno=accountno
        self.balance=0

    def check_balance(self):
        print(f"balance is {self.balance}")    

    def deposit(self,amount):
        self.balance+=amount
        print(f"you have deposited {amount} ")
        print(f"your bank balane is {self.balance}")  

    def withdraw(self,amount):
        if self.balance<amount:
            print("insufficient funds ")
        else:
            self.balance-=amount
            print(f"the amount withdrawn is {amount}" )
            print(f"your ccurrent balance is {self.balance}")      

class savingsaccount(account):
    
    def calaculate_intrest(self):
        intrest_rate=0.05
        intrest=self.balance*intrest_rate
        print(f"the intrest rate is {intrest} ")

    
class currentaccount(account):
    
    def withdraw(self,amount):
        overdraft=1000
        if self.balance+overdraft<amount:
            print("insufficient funds ")
        else:
            print(f"the amount withdrawn is {amount}" )
            print(f"your ccurrent balance is {self.balance}")      

    
class bank:
    def __init__(self,name,city):
        self.name=name
        self.city=city
        self.accounts={}

    def create_account(self,id,holder_name,type):
        if type=="savings":
            new_account=savingsaccount(id,holder_name)
        elif type=="current":
            new_account=currentaccount(id,holder_name)    
        self.accounts=new_account

        print("account suceessfull ")
        return new_account
    def get_account(self,id):
        if id not in self.account:
            print("not found")
        else:
            account=self.account[id]
            print(f"\n id: {account.id}\nholder name:{account.holder_name}")
            return account
        
pbi=bank("prasanna bank of india ","hospet")
s1=pbi.create_account(4546,"guru","savings")
s1.deposit(10000)
s1.withdraw(500)
s1.calaculate_intrest()





        