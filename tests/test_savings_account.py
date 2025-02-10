"""
Description: Unit tests for the SavingsAccount class.
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_savings_account.py
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

import unittest
from datetime import date, timedelta
from bank_account.bank_account import BankAccount
from bank_account.savings_account import SavingsAccount

class TestSavingsAccount(unittest.TestCase):
    def setUp(self):
        self.savings_account = SavingsAccount(1, 2, 500, 
                                              date(2025, 2, 7), 100.00)

    def test_init_attributes_set_to_parameter_values(self):
        # Arrange
        savings_account = SavingsAccount(1, 2, 500, date(2025, 2, 7), 100)
        # verify private attributes housed in BankAccount
        self.assertEqual(1, savings_account._BankAccount__account_number)
        self.assertEqual(2, savings_account._BankAccount__client_number)
        self.assertEqual(500, savings_account._BankAccount__balance)

        # verify protected attribute
        self.assertEqual(date(2025, 2, 7), savings_account._date_created)
        self.assertEqual(100.00, 
                         savings_account._SavingsAccount__minimum_balance)

    def test_init_invalid_minimum_balance_set_minimum_balance_to_default(self):
        # Arrange
        savings_account = SavingsAccount(1, 2, 500, date(2025, 2, 7), "one")

        # Act and Assert
        self.assertEqual(50.00, 
                         savings_account._SavingsAccount__minimum_balance)

    def test_get_service_charges_balance_greater_than_minimum_balance_set_to_base_service_charge(self):
        # Arrange
        greater_balance = SavingsAccount(1 , 2, 500, date(2025, 2, 7), 100)
        expected_charge = 0.50

        # Act and Assert    
        actual_charge = greater_balance.get_service_charges()

        self.assertEqual(expected_charge, round(actual_charge, 2))
    
    def test_get_service_charges_balance_equal_to_minimum_balance_set_to_base_service_charge(self):
        # Arrange
        equal_balance = SavingsAccount(1 , 2, 100, date(2025, 2, 7), 100)
        expected_charge = 0.50

        # Act and Assert    
        actual_charge = equal_balance.get_service_charges()

        self.assertEqual(expected_charge, round(actual_charge, 2))
    
    def test_get_service_charges_balance_less_than_minimum_balance_set_to_calculated_service_charge(self):
        # Arrange
        less_balance = SavingsAccount(1 , 2, 10, date(2025, 2, 7), 100)
        expected_charge = 1.0

        # Act and Assert    
        actual_charge = less_balance.get_service_charges()

        self.assertEqual(expected_charge, round(actual_charge, 2))
        
    def test_str_valid_values_return_formatted_string(self):
        # Arrange
        expected = ("Account Number: 1 Balance: $500.00\n"
                    + "Minimum Balance: $100.00 Account Type: Savings")
        # Act and Assert
        actual = str(self.savings_account)

        self.assertEqual(expected, actual)
    

        

        

