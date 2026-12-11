
class Login:
    def __init__(self):
        self.user={}
        self.ucase="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.lcase=self.ucase.lower()
        self.sym="@#$_-.:+&*"
    
    def create_account(self):
        print("----Create Account----")
        while True:
            try:
              print()
              id=int(input("Enter Account number: "))
              break
            except ValueError:
                print("Invalid account number")
            
        while True:
         pass1=input("Enter new Password: ")
         pass2=input("Please Re-enter the Password: ")
            
         has_upper = False
         has_lower = False
         has_symbol = False
         for ch in pass1:
            if ch in self.ucase:
                 has_upper = True
            elif ch in self.lcase:
                 has_lower = True
            elif ch in self.sym:
                 has_symbol = True


         if len(pass1)>=8:
            if pass1 == pass2:
                if has_upper and has_lower and has_symbol: 
                   self.user[id] = pass1
                   print("Account Created Successfully")
                   break
                else:
                    print("Password must contain uppercase, lowercase and symbol")
            else:   
                print("Passwords do not match")  
         else:
                print("Password must contain at least 8 characters")


    def user_login(self):
            print("----Login----")
            while True:
               try:
                 print()
                 user_id=int(input("Enter Account number: "))
               except ValueError:
                print("Invalid account number")
                return
            
               user_pass=input("Enter new Password: ")

               
               if user_id in self.user and self.user[user_id] == user_pass:
                  print("login Successfully")
                  break
               else:
                  print("Incorrect Account_no or Password...Please try again!")
           
           
                     

        
            
obj = Login()
obj.create_account()
obj.user_login()


            