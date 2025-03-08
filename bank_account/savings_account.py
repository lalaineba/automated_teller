"""
Description: A class to manage savings account objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "2.0.0"

from bank_account.bank_account import BankAccount
from datetime import date
from patterns.strategy import MinimumBalanceStrategy

class SavingsAccount(BankAccount):
    """
    SavingsAccount class: Maintains savings account data.
    """
    def __init__(self, account_number:int, 
                 client_number: int, 
                 balance: float, 
                 date_created: date,
                 minimum_balance: float):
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
            minimum_balance (float): A float value representing the minimum 
            value a balance can be before further service charges are applied.

        Raises:
            ValueError: When the account number and client numbers are not 
            integers.
        """
        super().__init__(account_number, client_number, balance, date_created)

        if isinstance(minimum_balance, (int,float)):
            self.__minimum_balance = float(minimum_balance)
        else: 
            self.__minimum_balance = float(50)

        self.__strategy = MinimumBalanceStrategy(minimum_balance)
    
    def __str__(self):
        """
        Returns a string representation of a SavingsAccount object.

        Returns:
            str: Savings account formatted as a string.
        """
        return (f"{super().__str__()}"
                + f"Minimum Balance: ${self.__minimum_balance:,.2f} "
                + f"Account Type: Savings")

    def get_service_charges(self) -> float:
        """
        Adds service charges based on the requirements.
        If the SavingsAccount balance is greater than or equal to the minimum
        balance, the service charge is set to the BASE_SERVICE_CHARGE value.
        Else, the service charge is calculated through
        BASE_SERVICE_CHARGE * SERVICE_CHARGE_PREMIUM.

        Returns:
            float: The calculated service charge amount.
        """
        """
        if self.balance >= self.__minimum_balance:
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE * \
                             self.SERVICE_CHARGE_PREMIUM

        return service_charge
        """
        return MinimumBalanceStrategy.calculate_service_charges(self)

