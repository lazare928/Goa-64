class Account:
    
    _account_counter = 0  

    def __init__(self, name, balance):
        self._name = name          
        self.__balance = balance    
        
        Account._account_counter += 1

    def _get_name(self):
        return self._name

    def __get_balance(self):

        return self.__balance

    def get_balance(self):
        return self.__get_balance()

    @staticmethod
    def get_account_count():

        return Account._account_counter
