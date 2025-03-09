"""
Description: A client program written to verify implementation 
of the Observer Pattern.
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Lalaine Balmediano"

# 1.  Import all BankAccount types using the bank_account package
#     Import date
#     Import Client
from bank_account import *
from datetime import date
from client import Client

# 2. Create a Client object with data of your choice.
try:
    client = Client(17, "Wonwoo", "Jeon", "wonu@pixell-river.com")

except ValueError as e:
    print(e)

# 3a. Create a ChequingAccount object with data of your choice, using the client_number 
# of the client created in step 2.
# 3b. Create a SavingsAccount object with data of your choice, using the client_number 
# of the client created in step 2.
try:
    chequing_account = ChequingAccount(1, 17, 5000, date(2025, 3, 8), 
                                       100, 0.05)

except ValueError as e:
    print(e)

try:
    savings_account = SavingsAccount(1, 17, 5000, date(2025, 3, 8), 100)

except ValueError as e:
    print(e)

# 4 The ChequingAccount and SavingsAccount objects are 'Subject' objects.
# The Client object is an 'Observer' object.  
# 4a.  Attach the Client object (created in step 1) to the ChequingAccount object (created in step 2).
# 4a.  Attach the Client object (created in step 1) to the SavingsAccount object (created in step 2).
chequing_account.append(client)
savings_account.append(client)




# 5a. Create a second Client object with data of your choice.
# 5b. Create a SavingsAccount object with data of your choice, using the client_number 
# of the client created in this step.
try:
    client = Client(6, "Mingyu", "Kim", "gyu@pixell-river.com")

except ValueError as e:
    print(e)

try:
    savings_account = SavingsAccount(2, 6, 6000, date(2025, 3, 8), 100)

except ValueError as e:
    print(e)


# 6. Use the ChequingAccount and SavingsAccount objects created 
# in steps 3 and 5 above to perform transactions (deposits and withdraws) 
# which would cause the Subject (BankAccount) to notify the Observer 
# (Client) as well as transactions that would not 
# cause the Subject to notify the Observer.  Ensure each 
# BankAccount object performs at least 3 transactions.
# REMINDER: the deposit() and withdraw() methods can raise exceptions
# ensure the methods are invoked using proper exception handling such 
# that any exception messages are printed to the console.

