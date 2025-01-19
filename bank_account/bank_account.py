"""
Description: A class to manage bank account objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

class BankAccount:
    """
    BankAccount class: maintains bank account data.
    """
    def __init__(self, account_number: int,
                 client_number: int,
                 balance: float):
        """
        Initializes class attributes with argument values.
        Args:
            account_number (int): An integer value representing the 
                                  bank account number.
            client_number (int): An integer value representing the client number
                                 representing the account holder.
            balance (float): A float value representing the current balance of
                             the bank account.

        Raises:
        """

        if isinstance(account_number, int):
            self.__account_number = account_number
        else:
            raise ValueError("Account number must be an integer.")
        
        if isinstance(client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("Client number must be an integer.")
        
        if isinstance(balance, float):
            self.__balance = float(balance)
        else: 
            balance = 0