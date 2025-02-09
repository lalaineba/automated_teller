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
    