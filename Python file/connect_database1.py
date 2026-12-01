import os
import psycopg2
import dotenv

dotenv.load_dotenv()

conn = None
cursor = None

try:
    # Connect to PostgreSQL
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS")
    )

    print("Database connected successfully!")

    # Create cursor
    cursor = conn.cursor()

    # Get author name from user
    author_name = input("Enter author name: ").strip()

    # Parameterized SQL query
    query = """
        SELECT DISTINCT b.title
        FROM books b
        JOIN book_authors ba
            ON b.book_id = ba.book_id
        JOIN authors a
            ON ba.author_id = a.author_id
        WHERE LOWER(TRIM(a.author_name)) = LOWER(%s);
    """

    cursor.execute(query, (author_name,))

    books = cursor.fetchall()

    # Display books
    if books:
        print("\nBooks written by", author_name, ":")

        for index, book in enumerate(books, start=1):
            print(f"{index}. {book[0]}")

    else:
        print("\nNo books are linked to this author.")
        print("Please check the author name and book-author records.")

except Exception as e:
    print("Database Error:", e)

finally:
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()

    print("\nDatabase connection closed.")
