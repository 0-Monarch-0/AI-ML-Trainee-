"""
I wrote this code to demonstrate basic API integration, json parsing and sqlite persistence.
I intentionally kept it simple for easy understanding and learning. 
so that each step(api fetching, storing, displaying) is easy to understand and debug.
Error handling is minimal but sufficient for this use case.(I Think).
"""


#Assumption : I am using Open Library API to fetch the data of "Science Fiction" books.

import sqlite3
import requests
from typing import List, Tuple

db_name = "scifi_books.db"
api_url = "https://openlibrary.org/subjects/science_fiction.json?limit=10"
#i set the limit to 10 so that i get to fetch the data easily and fast.

def setup_database():

    try:
        #connecting to db
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        #creating the table with columns: id, title, author, publication_year
        create_table_query="""
            CREATE TABLE IF NOT EXISTS books(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title  TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            );
        """ 
        cursor.execute(create_table_query)
        conn.commit()
        print(f"Database '{db_name}' created successfully")
    
    except sqlite3.Error as e:
        print(f"Database error:{e}")
    
    finally:
        if conn:
            conn.close()

def fetch_books_through_api() -> List[Tuple]:
    print(f"Fetching data from: {api_url}")

    try:
        response = requests.get(api_url)
        response.raise_for_status()

        data = response.json()
        works = data.get("works", [])

        cleaned_books = []

        for work in works:
            title = work.get("title","Unknow Title")

            author_list = work.get("authors", [])
            author_name = author_list[0].get("name","Uknown Author") if author_list else "Unknown Author"

            year = work.get("first_publish_year", 0)

            cleaned_books.append((title,author_name,year))

        print(f"Successfully fetched the books and parsed {len(cleaned_books)} books.")
        return cleaned_books
    
    except requests.exceptions.RequestException as e:
        print(f"API Request failed: {e}")
        return []

def save_books_in_db(books: List[Tuple]):
    #inserting the list of book tuples into the database.

    if not books:
        print("no books")
        return

    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        insert_query = "INSERT INTO books(title,author,publication_year) VALUES(?,?,?)"

        cursor.executemany(insert_query,books)
        #executemany is faster for bulk inserts(google said)

        conn.commit()
        print(f"saved{len(books)} books to db")

    except sqlite3.Error as e:
        print(f"error saving to db: {e}")
    
    finally:
        if conn:
            conn.close()

def display_stored_books():
    #printing the stored books from db to console.
    print("Stored books in Db")
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT id, title, author, publication_year FROM books")
        rows = cursor.fetchall()

        if not rows:
            print("library is empty")
        else:
            print(f"{'ID':<5} | {'Year':<6} | {'Author':<20} | {'Title'}")
            print("-" * 60)

            for row in rows:
                print(f"{row[0]:<5} | {row[3]:<6} | {row[2]:<20} | {row[1]}")

        
    except sqlite3.Error as e:
        print(f"Error reading db : {e}")
    
    finally:
        if conn:
            conn.close()

#main 
if __name__ == "__main__":
    
    #setting up Database
    setup_database()

    #fetching the data
    books_data = fetch_books_through_api()

    #storing the data
    save_books_in_db(books_data)

    #displaying the results
    display_stored_books()

