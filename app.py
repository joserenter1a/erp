# Container to design the application
# pip3 install pyqt6
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QLineEdit, QComboBox, QDateEdit, QTableWidget, QVBoxLayout, QHBoxLayout, QMessageBox, QTableWidgetItem, QHeaderView
from PyQt6.QtCore import QDate, Qt
from database import fetch_orders, add_orders, delete_orders


class ResourceApplication(QWidget):
    def __init__(self):
        super().__init__()
        self.settings() 
        self.initUI()
        self.load_table_data()

    # window configuration
    def settings(self):
        self.setGeometry(300, 300, 650, 500)
        self.setWindowTitle("Resource Planning Application")

    # UI Design
    def initUI(self):
        self.date_box = QDateEdit()
        self.date_box.setDate(QDate.currentDate())
        self.dropdown = QComboBox()
        self.quantity = QLineEdit()
        self.description = QLineEdit()

        self.btn_add = QPushButton("Add Order")
        self.btn_delete = QPushButton("Delete Order")
        self.btn_delete.setObjectName("btn_delete")

        self.table = QTableWidget(0,5)
        self.table.setHorizontalHeaderLabels(["id", "Date", "Product", "Quantity", "Description"])
        # edit table width
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # self.apply_styles()
        # Add Widgets to a layout
        self.setup_layout()

    def setup_layout(self):
        master = QVBoxLayout()
        row1 = QHBoxLayout()
        row2 = QHBoxLayout()
        row3 = QHBoxLayout()
        
        # Row 1
        row1.addWidget(QLabel("Date"))
        row1.addWidget(self.date_box)
        row1.addWidget(QLabel("Product"))
        row1.addWidget(self.dropdown)

        # Row 2
        row2.addWidget(QLabel("Quantity"))
        row2.addWidget(self.quantity)
        row2.addWidget(QLabel("Description"))
        row2.addWidget(self.description)

        row3.addWidget(self.btn_add)
        row3.addWidget(self.btn_delete)

        master.addLayout(row1)
        master.addLayout(row2)
        master.addLayout(row3)
        master.addWidget(self.table)

        self.populate_dropdown()

        # event handling for adding an order, when clicked call function
        self.btn_add.clicked.connect(self.add_order)
        self.btn_delete.clicked.connect(self.delete_order)

        self.setLayout(master)

    def apply_styles(self):
        self.setStyleSheet("""
                           QWidget{
                           
                            background-color: #d5e1eb;
                            font-size: 14px;
                            color: #333;

                           }

                           QLabel{
                            font-size:16px;
                            color: #76a0c4;
                            font-weight: bold;
                            padding: 5px;
                           }

                        QLineEdit, QComboBox, QDateEdit{
                        background-color: #fff;
                        font-size:14px;
                        color: #333;
                        border: 1px solid #b0bfc6;
                        border-radius: 15px;
                        padding: 5px;
                        }
                        QLineEdit:hover, QComboBox:hover, QDateEdit:hover{
                            border:1px solid #4caf50;
                        }
                        QLineEdit:focus, QComboBox:focus, QDateEdit:focus{
                            border:1px solid #4caf50;
                            background-color:#f5f9fc;

                        }  
                        QTableWidget{
                            background-color: #fff;
                            alternate-background-color: #f2f7fb
                            gridline-color: #c0c9d0;
                            selection-background-color: #4caf50;
                            selection-color: white;
                            font-size: 14px;
                            border 1px solid: #cfd9e1;
                         }
                           """)

    def populate_dropdown(self):
        products = ["Aborvitae", "Douglas Fir", "Japanese Maple", "Redmond Linden", "Vine Maple", "Western Red Cedar"]
        self.dropdown.addItems(products)

    def load_table_data(self):
        orders = fetch_orders()
        self.table.setRowCount(0)
        for row_idx, order in enumerate(orders):
            self.table.insertRow(row_idx)
            for col_idx, data in enumerate(order):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(data)))


    def clear_inputs(self):
        self.date_box.setDate(QDate.currentDate())
        self.dropdown.setCurrentIndex(0)
        self.quantity.clear()
        self.description.clear()


    def add_order(self):
        # capture the values selected from the interface
        date = self.date_box.date().toString("yyyy-MM-dd") # Datebox
        product = self.dropdown.currentText() #QComboBox
        quantity = self.quantity.text() #QLineEdit
        description = self.description.text()

        # Throw an exception if the inputs are empty
        if not quantity or not description:
            QMessageBox.warning(self, "Input Error", "quantity and Description can not be empty")
            return 
        
        if add_orders(date, product, quantity, description):
            self.load_table_data()
            # clear inputs after every selection
        else:
            QMessageBox.critical(self, "Error", "Failed to add expense")

    def delete_order(self):
        # capture selected row
        selected_row = self.table.currentRow()
        if selected_row == -1:
            QMessageBox(self, "Error", "Select a row to delete")
            return
        
        # capture table item order id
        order_id = int(self.table.item(selected_row, 0).text())
        confirm = QMessageBox.question(self, "Confirm", "Are you sure you want to delete?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if confirm == QMessageBox.StandardButton.Yes and delete_orders(order_id):
            self.load_table_data()