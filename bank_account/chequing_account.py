"""
Description: A class to manage chequing account objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "2.0.0"

from bank_account.bank_account import BankAccount
from datetime import date
from patterns.strategy import OverdraftStrategy

class ChequingAccount(BankAccount):
    """
    ChequingAccount class: Maintains chequing account data.
    """
    def __init__(self, account_number: int,
                 client_number: int,
                 balance: float,
                 date_created: date,
                 overdraft_limit: float,
                 overdraft_rate: float):
        """
        Initializes the class attributes with the argument values.
        Args:
            account_number (int): An integer value representing the 
            bank account number.
            client_number (int): An integer value representing the client 
            number representing the account holder.
            balance (float): A float value representing the current balance of
            the bank account.
            date_created (date): Represents a date in the calendar.
            overdraft_limit (float): A float value representing the maximum 
            amount a balance can be overdrawm (below 0.00) before overdraft 
            fees are applied.
            overdraft_rate (float): A float value representing the rate to 
            which overdraft fees will be applied.

        Raises:
            ValueError: When the account number and client numbers are not 
            integers.
        """
        super().__init__(account_number, client_number, balance, date_created)

        if isinstance(overdraft_limit, (int,float)):
            self.__overdraft_limit = float(overdraft_limit)
        else: 
            self.__overdraft_limit = float(-100)
    
        if isinstance(overdraft_rate, (int, float)):
            self.__overdraft_rate = float(overdraft_rate)
        else:
            self.__overdraft_rate = 0.05
        
        self.__strategy = OverdraftStrategy(overdraft_limit, overdraft_rate)
    
    def __str__(self):
        """
        Returns a string representation of a ChequingAccount object.

        Returns:
            str: Chequing account formatted as a string.
        """
        return (f"{super().__str__()}"
                + f"Overdraft Limit: ${self.__overdraft_limit:,.2f} "
                + f"Overdraft Rate: {self.__overdraft_rate:.2%} "
                + f"Account Type: Chequing")
    
    def get_service_charges(self) -> float:
        """
        Adds service charges based on the requirements.
        If the ChequingAccount balance is greater than or equal to the 
        overdraft limit, then the service charge is set to the 
        BASE_SERVICE_CHARGE value.
        Else, the service charge is calculated by a formula.

        Returns:
            float: The calculated service charge amount.
        """
        """
        if self.balance >= self.__overdraft_limit: 
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE + \
                            (self.__overdraft_limit - self.balance) * \
                            self.__overdraft_rate
        
        return service_charge
        """
        
        return OverdraftStrategy.calculate_service_charges(account)
