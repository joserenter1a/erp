# Parent container for application
import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from database import init_db
from app import ResourceApplication 

def main():
    app = QApplication(sys.argv)

    if not init_db("orders.db"):
        QMessageBox.critical(None, "Error", "Could not load your database")
        sys.exit(1)

    window = ResourceApplication()
    window.show()


    sys.exit(app.exec())

if __name__ == '__main__':
    main()