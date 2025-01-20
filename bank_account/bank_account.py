"""
Description: A class to manage bank account objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

class BankAccount:
    """
    Represents a bank account.
    """
    def __init__(self, account_number: int,
                 client_number: int,
                 balance: float):
        """
        Initializes a new bank account object with an account number, client 
        number, and balance.
        
        Args:
            account_number (int): An integer value representing the 
                                  bank account number.
            client_number (int): An integer value representing the client number
                                 representing the account holder.
            balance (float): A float value representing the current balance of
                             the bank account.

        Raises:
            ValueError: when the account number and client numbers are not 
                        integers.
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
            self.__balance = 0
    
    # ACCESSORS
    @property
    def account_number(self) -> int:
        """
        Accessor for the account_number attribute.
        
        Returns:
            int: The bank account number of the client.
        """
        return self.__account_number
    
    @property
    def client_number(self) -> int:
        """
        Accessor for the client_number attribute.
        
        Returns:
            int: The client number of the account holder.
        """
        return self.__client_number

    @property
    def balance(self) -> float:
        """
        Accessor for the balance attribute.

        Returns:
            float: The current balance of the bank account. 
        """
        return self.__balance
    
    def update_balance(self, amount: float) -> None:
        """
        Update the balance of the BankAccount.
        Positive amount received is deposit and will be added to the current 
        account balance and negative amount received will reduce the balance.
        
        Args: 
            amount (float): The amount of transaction. 
            
        """
        
        if isinstance(amount, float):
            update_balance = float(amount + self.__balance)
            self.__update_balance = update_balance
        
        if not isinstance(amount, (int, float)):
            self.__balance = balance
    
    def deposit(self, amount: float):
        """
        Deposit and update the balance of the BankAccount if the amount 
        received is positive and valid. 

        Args:
            amount (float): The amount of transaction. 

        Raises:
            ValueError: When the amount received is non-numeric and negative.
        """
        if not isinstance(amount, (int, float)):
            raise ValueError("Deposit amount: {amount} must be numeric.")

        if amount < 0:
            raise ValueError("Deposit amount: ${amount} must be positive.")
        
        self.__update_balance += amount
        
    def withdraw(self, amount: float):
        """
        Withdraw and update the balance of the BankAccount if the amount 
        received is positive and valid. 

        Args:
            amount (float): The amount of transaction. 

        Raises:
            ValueError: When the amount received is non-numeric and negative.
        """
        if not isinstance(amount, (int, float)):
            raise ValueError("Withdraw amount: {amount} must be numeric.")

        if amount < 0:
            raise ValueError("Withdrawal amount: ${amount} must be positive.")

        if amount > self.__balance:
            raise ValueError("Withdrawal amount: ${amount} must not exceed the "
                             + "account balance: ${self.__balance}")

        self.__update_balance -= amount
    
    def __str__(self) -> str:
        """
        Return a string representation of the bank_account object.

        Returns:
            str: The bank_account instance formatted as a string.
        """
        return (f"Account Number: {self.__account_number} "
                + f"Balance: ${self.__balance:,.2f}\n")

