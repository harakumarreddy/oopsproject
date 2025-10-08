class account:
    def __init__(self,name,balance):
        self.name=name
        self._balance=balance
    def show_balance(self):
        print(f'{self.name} balance:{self._balance}')

class savings_account(account):
    def __init__(self, name, pin, balance):
        super().__init__(name, balance)
        self.pin=pin

    def show_details(self):
        print(f"Savings Account Holder: {self.name}")
        print(f"Balance: {self._balance}")
        print(f"PIN: {self.pin}")

class business_account(account):
    def __init__(self,business_name, balance):
        super().__init__(business_name, balance)

    def show_details(self):
        print(f'business account name: {self.name}')
        print(f'balance: {self._balance}')

class savings_account_test(account):
    def __init__(self, name,pin):
        super().__init__(name,pin)

    def check_balance(self,enter_pin):
        if enter_pin!=self.pin:
            print("invalid pin please try gain")
        else:
            print(f'{self.name} balance is :{self._balance}')    



savings_acc=savings_account("hara",1234,2000)
savings_acc.show_details()
print("==========================================")
business_acc=business_account("coramandal",5000)
business_acc.show_details()





        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        