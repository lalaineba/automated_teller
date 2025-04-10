__author__ = "ACE Faculty"
__version__ = "2.0.0"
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
        self.client_number_edit.textChanged.connect(self.__on_text_changed)
        self.account_table.cellClicked.connect(self.__on_select_account)
        self.filter_button.clicked.connect(self.__on_filter_clicked)

    @Slot()
    def __on_lookup_client(self):
        """
        This method is a slot for the signal that occurs when the 
        user clicks the Lookup Client button.
        """
        try:
            client_number = int(self.client_number_edit.text())
        
        except ValueError: 
            QMessageBox.information(self, "Input Error", \
                "The client number must be a numeric value.", QMessageBox.Ok)

            self.reset_display()
            return
        
        if client_number not in self.__client_listing:
            QMessageBox.information(self, "Not Found", \
                f"Client number: {client_number} not found.", QMessageBox.Ok)

            self.reset_display()
            return
        
        else:
            client = self.__client_listing[client_number]

            self.client_info_label.setText\
                (f"Client Name: {client.first_name} {client.last_name}")

        self.account_table.setRowCount(0)
        row = 0

        for account in self.__accounts.values():
            if account.client_number == client_number:
                self.account_table.insertRow(row)

                account_number_item = QTableWidgetItem\
                    (str(account.account_number))
                balance_item = QTableWidgetItem(f"${account.balance:,.2f}")
                date_created_item = QTableWidgetItem(str(account._date_created))
                account_type_item = QTableWidgetItem(account.__class__.__name__)
                
                # Text alignment
                account_number_item.setTextAlignment(Qt.AlignCenter)
                balance_item.setTextAlignment(Qt.AlignRight | Qt.AlignCenter)
                date_created_item.setTextAlignment(Qt.AlignCenter)
                account_type_item.setTextAlignment(Qt.AlignCenter)
            
                # Place items to the table
                self.account_table.setItem(row, 0, account_number_item)
                self.account_table.setItem(row, 1, balance_item)
                self.account_table.setItem(row, 2, date_created_item)
                self.account_table.setItem(row, 3, account_type_item)

                row += 1

        self.account_table.resizeColumnsToContents()

        self.__toggle_filter(False)
    
    @Slot()
    def __on_text_changed(self):
        """
        This method is a slot for the signal that occurs when the user modifies
        the client number in the client_number_edit widget. 
        """
        self.account_table.setRowCount(0)
    
    @Slot(int, int)
    def __on_select_account(self, row: int, column: int) -> None:
        """
        This method is a slot for the signal that occurs when the user clicks
        on an account. Obtains values from a clicked row.

        Args:
            row (int): Row that has been clicked on.
            column(int): Column that has been clicked on.
        """
        account_number_item = self.account_table.item(row, 0).text()
        account_number = int(account_number_item)

        # Validation (not visible): account_number is null
        if account_number_item is None:
            QMessageBox.information(self, "Invalid Selection", \
                "Please select a valid record.", QMessageBox.Ok)
            return

        if account_number in self.__accounts:
            account = self.__accounts[account_number]
            account_details = AccountDetailsWindow(account)

            # Connect signal emitted by AccountDetailsWindow to slot
            account_details.balance_updated.connect(self.__update_data)

            account_details.exec_()

        # Validation (not visible): selected account not in accounts dictionary
        else:
            QMessageBox.information(self, "No Bank Account", \
                "Bank Account selected does not exist.", QMessageBox.Ok)      
    
    @Slot(BankAccount)
    def __update_data(self, account: BankAccount):
        """
        Updates the balance based on the updates (successful transactions) 
        made in another window. This slot receives the signal from the 
        AccountDetailsWindow.

        Args:
            account (BankAccount): The bank account to be updated.
        """
        for row in range(self.account_table.rowCount()):
            if self.account_table.item(row, 0).text() ==\
                    str(account.account_number):
                self.account_table.item(row, 1).setText\
                    (f"${account.balance:,.2f}")
            
            self.__accounts[account.account_number] = account
            update_data(account)

    @Slot()
    def __on_filter_clicked(self):
        """
        This method is a slot for the signal that occurs when the 
        user clicks the Apply Filter button.
        """
        if self.filter_edit.text() == "Apply Filter":
            filter_column =self.filter_combo_box.currentIndex()
            filter_text = self.filter_edit.text()

        # filter(filter_index, filter_text):
        for row in range(self.account_table.rowCount()):
            filter_item = self.account_table.item(row, filter_column)
            if filter_text in filter_item.text():
                self.account_table.setRowHidden(row, False)

            else:
                self.account_table.setRowHidden(row, False)
            
            self.__toggle_filter(True)

        else:
            self.__toggle_filter(False)
    
    def __toggle_filter(self, filter_on: bool):
        """
        This method toggles the display of the filter widgets to indicate to 
        the user whether or not the filtering is currently taking place.
        
        Args:
            filter_on (bool): True if filtering is currently in place. False if
            filtering is currently not in place. 
        """
        filter_on = self.filter_button.setEnabled(True)

        if isinstance (filter_on, True):
            self.filter_button.setText("Reset")
            self.filter_combo_box.setEnabled(False)
            self.filter_edit.setEnabled(False)
            self.filter_label.setText("Data is Currently Filtered.")
        
        else: 
            self.filter_button.setText("Apply Filter")
            self.filter_combo_box.setEnabled(True)
            self.filter_edit.setEnabled(True)
            self.filter_label.setText("")
            self.filter_combo_box.setCurrentIndex(0)
        
            for row in range(self.account_table.rowCount()):
                self.account_table.setRowHidden(row, False)
                self.filter_label.setText("Data is Not Currently Filtered.")
            





            

        
        










        
