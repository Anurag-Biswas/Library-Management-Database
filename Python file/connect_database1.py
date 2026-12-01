import psycopg2
import os
import dotenv

dotenv.load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5432"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASS")
)
print("Done! Database is connected to python.")

cur = conn.cursor()

author_name = input("Enter author name: ")
cur.execute("""
    SELECT b.title FROM books b
    JOIN book_authors ba ON b.book_id = ba.book_id
    JOIN authors a ON ba.author_id = a.author_id
    WHERE a.author_name = %s
""", (author_name,))

print("Books by", author_name, ":")
for row in cur.fetchall():
    print(row[0])

cur.close()
conn.close()

Output:-
PS C:\Users\hp\Documents\pythonProgram> python Inheritance\connect_database1.py
Done! Database is connected to python.
Enter author name: Robert Martin
Books by Robert Martin :
Python Programming  
