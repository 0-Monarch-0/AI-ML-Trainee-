import sqlite3
import csv

db_name = "users.db"
csv_file = "users.csv"

def setup_database():
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
            );
        """)

        conn.commit()
        print("database and users table created.")
    
    except sqlite3.Error as e:
        print(f"database error: {e}")

    finally:
        if conn:
            conn.close()

def import_csv_to_db():
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        with open(csv_file, newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                cursor.execute(
                    "INSERT INTO users (name, email) Values(?,?)",
                    (row["name"], row["email"])
                )
            conn.commit()
            print("csv data imported.")
    
    except FileNotFoundError:
        print("csv file not found.")
    
    except sqlite3.Error as e:
        print(f"error inserting data: {e}")
    
    finally:
        if conn:
            conn.close()

def display_users():
    try:
        conn=sqlite3.connect(db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT * From users")
        rows = cursor.fetchall()

        print("\nStored users:")
        for row in rows:
            print(row)
    except sqlite3.Error as e:
        print(f"error reading data: {e}")

    finally :
        if conn:
            conn.close()

if __name__ == "__main__":

    setup_database()
    import_csv_to_db()
    display_users()