# Container for SQL Queries
# Builds out SQL CRUD functionality

from PyQt6.QtSql import QSqlDatabase, QSqlQuery

def init_db(db_name):


    database = QSqlDatabase.addDatabase("QSQLITE")
    database.setDatabaseName(db_name)

    # if the db does not exist, create one :)
    if not database.open():
        return False 
    
    # initialize db table
    query = QSqlQuery()
    query.exec("""
                CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT, 
                    product TEXT,
                    quantity INTEGER,
                    description TEXT
                )
                """)
    return True

def fetch_orders():
    # grab the orders sorted by date
    query = QSqlQuery("SELECT * from orders ORDER BY date DESC")
    orders = []
    while query.next():
        # five iterations for each data column in the table
        row = [query.value(i) for i in range(5)]
        orders.append(row)
    return orders 

def add_orders(date, product, quantity, desc):
    query = QSqlQuery("")
    query.prepare("""
                  INSERT INTO orders (date, product, quantity, description)
                  VALUES (?, ?, ?, ?)
                  
                  """)
    query.addBindValue(date)
    query.addBindValue(product)
    query.addBindValue(quantity)
    query.addBindValue(desc)
    
    # add data to the database
    return query.exec()

def delete_orders(order_id):
    query = QSqlQuery()
    query.prepare("DELETE FROM orders WHERE id = ?")
    query.addBindValue(order_id)
    return query.exec()