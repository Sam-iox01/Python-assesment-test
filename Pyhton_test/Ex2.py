class AccountLockedError(Exception):
    pass

class LoginSystem:
    def _init_(self):
        self.__password = 'python@123'   # Private variable
        self.__attempts = 3              # Private variable
    
    def login(self, password):
        try:
            if password != self.__password:
                self.__attempts -= 1
                print(f"Wrong password! Attempts left: {self.__attempts}")
                
                if self.__attempts == 0:
                    raise AccountLockedError("Account locked due to too many failed attempts")
            else:
                print("Login successful!")
        except AccountLockedError as e:
            print(e)    
        finally:
            print("Login attempt completed.")
                
login_system = LoginSystem()
login_system.login("wrongpassword")  # Attempt 1    
login_system.login("wrongpassword")  # Attempt 2
login_system.login("wrongpassword")  # Attempt 3, should lock the account
login_system.login("python@123")  # Attempt to login after account is locked
