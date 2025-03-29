__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Lalaine Balmediano"

from PySide6.QtWidgets import QTableWidgetItem, QMessageBox
from PySide6.QtCore import Qt, Slot

from ui_superclasses.lookup_window import LookupWindow
from user_interface.account_details_window import AccountDetailsWindow
from user_interface.manage_data import load_data
from user_interface.manage_data import update_data
from bank_account.bank_account import BankAccount

class ClientLookupWindow(LookupWindow):
    """
    Represents a window that provides the UI for client lookup.
    This is where the event handling for client lookup takes place.
    """
    def __init__(self):
        """
        Initializes a new instance of the client lookup.
        """
        super().__init__()
        
        self.__client_listing, self.__accounts = load_data()

        self.lookup_button.clicked.connect(self.__on_lookup_client)
        #self.client_number_edit.textChanged.connect(self.__on_text_changed)
        #self.account_table.cellClicked.connect(self.__on_select_account)

    @Slot()
    def __on_lookup_client(self):
        """
        This method is a slot for the signal that occurs when the 
        user clicks the Lookup Client button.
        """
        client_number = int(self.client_number_edit.text())
        if not isinstance (client_number, int):
            reply = QMessageBox.information(self, "Input Error", \
                "The client number must be a numeric value.", QMessageBox.OK)

            if reply == QMessageBox.OK:
                self.reset_display()
        
            return
        
        if client_number not in self.__client_listing.keys():
            reply = QMessageBox.information(self, "Not Found", \
                f"Client number: {client_number} not found.", QMessageBox.OK)
            
            if reply == QMessageBox.OK:
                self.reset_display()
            
            return
        
        else:
            first_name = self.__client_listing.get("first_name")
            last_name = self.__client_listing.get("last_name")

            self.client_info_label.setText\
                (f"Client Name: {first_name} {last_name}")

        for account in self.__accounts:
            if client_number == self.__accounts[client_number]:

                row_position = self.account_table.rowCount()
                self.account_table.insertRow(row_position)

                account_number_item = QTableWidgetItem(str(self.__accounts.get("account_number")))
                self.account_table.setItem(0, 0, account_number_item)
                account_number_item.setTextAlignment(Qt.AlignCenter)

                # Missing $ :.,2f
                balance_item = QTableWidgetItem(self.__accounts.get("balance"))
                self.account_table.setItem(0, 1, balance_item)

                date_created_item = QTableWidgetItem(str(self.__accounts.get("date_created")))
                self.account_table.setItem(0, 2, date_created_item)
                date_created_item.setTextAlignment(Qt.AlignCenter)

                account_type_item = QTableWidgetItem(self.__accounts.get(__class__.__name__))
                self.account_table.setItem(0, 3, account_type_item)
                account_type_item.setTextAlignment(Qt.AlignCenter)

            self.account_table.resizeColumnsToContents()









        
