import sqlite3
from PersonManager import PersonManager

# This class 'Inherits' from PersonManager
class EmployeeManager(PersonManager):
    
    # 1. Implementation of 'Insert person' for Employees
    def insert_person(self, data_tuple):
        """
        Takes a tuple: (name, surname, cell, email)
        Connects to SQLite and inserts into the Employee table.
        """
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # SQL Query matching your DB Browser structure
        query = """INSERT INTO Employee 
                   (employee_name, employee_surname, employee_cell_number, employee_email) 
                   VALUES (?, ?, ?, ?)"""
        
        cursor.execute(query, data_tuple)
        conn.commit()
        conn.close()
        print("Employee record created successfully.")

    # 2. Implementation of 'Remove person'
    def remove_person(self, employee_id):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Employee WHERE employee_id = ?", (employee_id,))
        conn.commit()
        conn.close()
        print(f"Employee ID {employee_id} has been removed.")

    # 3. Implementation of 'Display All'
    def display_all(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Employee")
        employees = cursor.fetchall()
        
        print("\n--- London Roots Employee List ---")
        for emp in employees:
            print(f"ID: {emp[0]} | Name: {emp[1]} {emp[2]} | Email: {emp[4]}")
        conn.close()