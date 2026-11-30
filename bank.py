class bank:
    def __init__(self,acc_no,balance):
        self.acc_no=acc_no
        self.balance=balance


    def deposit(self,amount):
        self.balance=self.balance+amount    
        

    def get_balance(self):
        print(f"Remaining Balance: {self.balance}")    

            


        


b1=bank(1234,10000) 
b1.deposit(2000)
b1.get_balance()