"""
Description: Unit tests for the BankAccount class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_bank_account.py
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

import unittest
from client.client import Client
from bank_account.bank_account import BankAccount

class TestBankAccount(unittest.TestCase):
    # setUp for test cases with repetitive preconditions.
    def setUp(self):
        self.bank_account = BankAccount(516, 17, 9900.00)

    def test_init_valid_arguments_attributes_set(self):
        # Arrange and Act
        bank_account = BankAccount(516, 17, 9900.00)

        # Assert
        self.assertEqual(516, bank_account._BankAccount__account_number)
        self.assertEqual(17, bank_account._BankAccount__client_number)
        self.assertEqual(9900.00, bank_account._BankAccount__balance)
    
    def test_init_non_numeric_balance_set_balance_to_zero(self):
        # Arrange And Act
        bank_account = BankAccount(516, 17,"one")

        # Assert
        self.assertEqual(0, bank_account._BankAccount__balance)
    
    def test_init_non_numeric_account_number_raises_valueerror(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            bank_account = BankAccount("one", 17, 9900.00)
    
    def test_init_non_numeric_client_number_raises_valueerror(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            bank_account = BankAccount(516, "one", 9900.00)
    
    def test_account_number_accessor_valid_account_number_returned(self):
        # Act and Assert
        self.assertEqual(516, self.bank_account.account_number)
    
    def test_client_number_accessor_valid_client_number_returned(self):
        # Act and Assert
        self.assertEqual(17, self.bank_account.client_number)

    def test_client_number_accessor_valid_client_number_returned(self):
        # Act and Assert
        self.assertEqual(9900.00, self.bank_account.balance)

    def test_update_balance_positive_amount_received_updates_balance_attribute(self):
        # Arrange
        update_balance = self.bank_account.update_balance(99)

        # Act and Assert
        self.assertEqual(9999.00, round(self.bank_account._BankAccount__balance, 2))
        # self.assertEqual(update_balance, round(self.bank_account._BankAccount__balance, 2))


    # def test_update_balance_negative_amount_received_updates_balance_attribute(self):




