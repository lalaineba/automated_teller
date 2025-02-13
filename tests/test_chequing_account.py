"""
Description: Unit tests for the ChequingAccount class.
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_chequing_account.py
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

import unittest
from datetime import date
from bank_account.bank_account import BankAccount
from bank_account.chequing_account import ChequingAccount

class TestChequingAccount(unittest.TestCase):
    # setUp for test cases with repetitive preconditions.
    def setUp(self):
        self.chequing_account = ChequingAccount(1, 2, 500, date(2025, 2, 7), 
                                                100.00, 0.05)
    
    def test_init_valid_arguments_attributes_set(self):
        # Arrange and Act
        chequing_account = ChequingAccount(1, 2, 500, 
                                           date(2025, 2, 7), 100.00, 0.05)
        # verify private attributes housed in BankAccount
        self.assertEqual(1, chequing_account._BankAccount__account_number)
        self.assertEqual(2, chequing_account._BankAccount__client_number)
        self.assertEqual(500, chequing_account._BankAccount__balance)

        # verify protected attribute
        self.assertEqual(date(2025, 2, 7), chequing_account._date_created)
        self.assertEqual(100.00, 
                         chequing_account._ChequingAccount__overdraft_limit)
        self.assertEqual(0.05, 
                         chequing_account._ChequingAccount__overdraft_rate)

    def test_init_invalid_overdraft_limit_set_overdraft_limit_to_default(self):
        # Arrange
        chequing_account = ChequingAccount(1, 2, 500, 
                                           date(2025, 2, 7), "one", 0.05)

        # Act and Assert
        self.assertEqual(-100, 
                         chequing_account._ChequingAccount__overdraft_limit)

    def test_init_invalid_overdraft_rate_set_overdraft_rate_to_default(self):
        # Arrange
        chequing_account = ChequingAccount(1, 2, 500, 
                                           date(2025, 2, 7), 100.00, "one")

        # Act and Assert
        self.assertEqual(0.05, 
                         chequing_account._ChequingAccount__overdraft_rate)
    
    def test_init_invalid_date_type_set_date_to_date_today(self):
        # Arrange
        chequing_account = ChequingAccount(1, 2, 500, "N/A", 100.00, 0.05)

        # Act and Assert
        self.assertEqual(date.today(), chequing_account._date_created)

    def test_get_service_charges_balance_greater_than_overdraft_limit_set_base_service_charge(self):
        # Arrange
        expected_value = 0.50

        # Act and Assert
        actual_service_charge = self.chequing_account.get_service_charges()

        self.assertEqual(expected_value, round(actual_service_charge, 2))
    
    def test_get_service_charges_balance_less_than_overdraft_limit_set_calculated_service_charge(self):
        # Arrange
        chequing_account = ChequingAccount(1, 2, 50, 
                                           date(2025, 2, 7), 100.00, 0.05)
        expected_value = 3.00

        # Act and Assert
        actual_service_charge = chequing_account.get_service_charges()

        self.assertEqual(expected_value, round(actual_service_charge, 2))

    def test_get_service_charges_balance_equal_to_than_overdraft_limit_set_base_service_charge(self):
        # Arrange
        chequing_account = ChequingAccount(1, 2, 100, 
                                           date(2025, 2, 7), 100.00, 0.05)
        expected_value = 0.50

        # Act and Assert
        actual_service_charge = chequing_account.get_service_charges()

        self.assertEqual(expected_value, round(actual_service_charge, 2))

    def test_str_valid_input_returns_formatted_string(self):
        # Arrange
        expected = ("Account Number: 1 Balance: $500.00\n"
                   + "Overdraft Limit: $100.00 Overdraft Rate: 5.00% "
                   + "Account Type: Chequing")
        
        # Act and Assert
        self.assertEqual(expected, str(self.chequing_account))
