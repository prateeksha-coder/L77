# ============================================================
# Joins in SQL
# Activity: Book Library Explorer
# ============================================================

import sqlite3
import pandas as pd

# ---- PART 1: What is a JOIN - Build and Explore the Tables ----

conn = sqlite3.connect(':memory:')

conn.execute("""CREATE TABLE author (
    author_id   INTEGER PRIMARY KEY,
    author_name TEXT NOT NULL UNIQUE
)""")

conn.execute("""CREATE TABLE book (
    book_id    INTEGER PRIMARY KEY,
    book_title TEXT NOT NULL,
    author_id  INTEGER
)""")

conn.executemany("INSERT INTO author VALUES (?, ?)", [
    (1, 'Roald Dahl'),
    (2, 'J.K. Rowling'),
    (3, 'Rick Riordan'),
    (4, 'Jeff Kinney'),
    (5, 'Dav Pilkey'),
    (6, 'Lemony Snicket'),
])

conn.executemany("INSERT INTO book VALUES (?, ?, ?)", [
    (1, 'Charlie and the Chocolate Factory',       1),
    (2, 'James and the Giant Peach',               1),
    (3, 'Harry Potter and the Philosophers Stone', 2),
    (4, 'Harry Potter and the Chamber of Secrets', 2),
    (5, 'The Lightning Thief',                     3),
    (6, 'The Sea of Monsters',                     3),
    (7, 'Diary of a Wimpy Kid',                    4),
])

conn.commit()

authors = pd.read_sql("SELECT * FROM author", conn)
books   = pd.read_sql("SELECT * FROM book", conn)
print("Author table:")
print(authors)
print()
print("Book table:")
print(books)
print()


# ---- PART 2: INNER JOIN ----

inner = pd.read_sql(
    "SELECT author.author_name, book.book_title "
    "FROM author INNER JOIN book ON author.author_id = book.author_id",
    conn
)
print("INNER JOIN - authors matched with their books:")
print(inner)
print()


# ---- PART 3: LEFT JOIN ----

left = pd.read_sql(
    "SELECT author.author_name, book.book_title "
    "FROM author LEFT JOIN book ON author.author_id = book.author_id",
    conn
)
print("LEFT JOIN - all authors, NULL where no book found:")
print(left)
print()


# ---- PART 4: CROSS JOIN ----

cross = pd.read_sql(
    "SELECT author.author_name, book.book_title "
    "FROM author CROSS JOIN book WHERE author.author_id <= 2",
    conn
)
print("CROSS JOIN - first 2 authors paired with every book:")
print(cross)
print()


# ---- PART 5: UNION ----

union = pd.read_sql(
    "SELECT author_name AS name, 'Author' AS type FROM author "
    "UNION "
    "SELECT book_title AS name, 'Book' AS type FROM book",
    conn
)
print("UNION - all author names and book titles combined:")
print(union)

# ---- PART 6: INNER JOIN with WHERE ----
# Find books written by Roald Dahl

roald = pd.read_sql(
    """
    SELECT author.author_name, book.book_title
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    WHERE author.author_name = 'Roald Dahl'
    """,
    conn
)

print("Books written by Roald Dahl:")
print(roald)
print()


# ---- PART 7: INNER JOIN with ORDER BY ----
# Display all books in alphabetical order

sorted_books = pd.read_sql(
    """
    SELECT author.author_name, book.book_title
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    ORDER BY book.book_title
    """,
    conn
)

print("All books in alphabetical order:")
print(sorted_books)
print()


# ---- PART 8: Count books by each author ----
# GROUP BY with JOIN

book_count = pd.read_sql(
    """
    SELECT author.author_name,
           COUNT(book.book_id) AS total_books
    FROM author
    LEFT JOIN book
    ON author.author_id = book.author_id
    GROUP BY author.author_id, author.author_name
    """,
    conn
)

print("Number of books written by each author:")
print(book_count)
print()


# ---- PART 9: Authors with more than one book ----

multiple_books = pd.read_sql(
    """
    SELECT author.author_name,
           COUNT(book.book_id) AS total_books
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    GROUP BY author.author_id, author.author_name
    HAVING COUNT(book.book_id) > 1
    """,
    conn
)

print("Authors who have written more than one book:")
print(multiple_books)
print()


# ---- PART 10: Authors who have no books ----

no_books = pd.read_sql(
    """
    SELECT author.author_name
    FROM author
    LEFT JOIN book
    ON author.author_id = book.author_id
    WHERE book.book_id IS NULL
    """,
    conn
)

print("Authors who have no books:")
print(no_books)
print()


# ---- PART 11: Display author ID and book details ----

book_details = pd.read_sql(
    """
    SELECT author.author_id,
           author.author_name,
           book.book_id,
           book.book_title
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    """,
    conn
)

print("Detailed author and book information:")
print(book_details)
print()


# ---- PART 12: JOIN with LIKE ----
# Find books whose title contains "Harry"

harry_books = pd.read_sql(
    """
    SELECT author.author_name, book.book_title
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    WHERE book.book_title LIKE '%Harry%'
    """,
    conn
)

print("Books containing 'Harry' in the title:")
print(harry_books)
print()


# ---- PART 13: JOIN with multiple conditions ----
# Find books written by authors whose ID is less than or equal to 3

selected_authors = pd.read_sql(
    """
    SELECT author.author_name, book.book_title
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    WHERE author.author_id <= 3
    ORDER BY author.author_name
    """,
    conn
)

print("Books by authors with ID <= 3:")
print(selected_authors)
print()


# ---- PART 14: Count total books ----

total_books = pd.read_sql(
    """
    SELECT COUNT(*) AS total_books
    FROM book
    """,
    conn
)

print("Total number of books:")
print(total_books)
print()


# ---- PART 15: Find authors with exactly 2 books ----

two_books = pd.read_sql(
    """
    SELECT author.author_name,
           COUNT(book.book_id) AS total_books
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    GROUP BY author.author_id, author.author_name
    HAVING COUNT(book.book_id) = 2
    """,
    conn
)

print("Authors with exactly 2 books:")
print(two_books)
print()


# ---- PART 16: UNION ALL ----
# Combine authors and books without removing duplicates

union_all = pd.read_sql(
    """
    SELECT author_name AS name, 'Author' AS type
    FROM author

    UNION ALL

    SELECT book_title AS name, 'Book' AS type
    FROM book
    """,
    conn
)

print("UNION ALL - authors and books:")
print(union_all)
print()


# ---- PART 17: LEFT JOIN with author ID ----
# Show all authors, including authors without books

author_books = pd.read_sql(
    """
    SELECT author.author_id,
           author.author_name,
           book.book_title
    FROM author
    LEFT JOIN book
    ON author.author_id = book.author_id
    ORDER BY author.author_id
    """,
    conn
)

print("All authors with their books:")
print(author_books)
print()


# ---- PART 18: Find number of books written by Roald Dahl ----

roald_count = pd.read_sql(
    """
    SELECT author.author_name,
           COUNT(book.book_id) AS total_books
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    WHERE author.author_name = 'Roald Dahl'
    GROUP BY author.author_name
    """,
    conn
)

print("Number of books written by Roald Dahl:")
print(roald_count)
print()


# ---- PART 19: CROSS JOIN with selected authors ----
# Pair selected authors with every book

cross_selected = pd.read_sql(
    """
    SELECT author.author_name,
           book.book_title
    FROM author
    CROSS JOIN book
    WHERE author.author_id IN (1, 2)
    """,
    conn
)

print("Selected authors paired with every book:")
print(cross_selected)
print()


# ---- PART 20: Find books written by authors whose name starts with R ----

r_authors = pd.read_sql(
    """
    SELECT author.author_name,
           book.book_title
    FROM author
    INNER JOIN book
    ON author.author_id = book.author_id
    WHERE author.author_name LIKE 'R%'
    """,
    conn
)

print("Books written by authors whose name starts with R:")
print(r_authors)
print()

conn.close()
