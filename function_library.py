import books_info

# Add Books
def add_Books():
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    copies = input("Enter number of copies (1-20): ").strip()
    if not title or not author:
        print("Title and author must not be empty.")
        return
    try:
        copies = int(copies)
        if not (1 <= copies <= 20):
            print("Copies must be between 1 and 20.")
            return
    except ValueError:
        print("Copies must be a number.")
        return
    book_id = f"B{books_info.counter:03}"
    books_info.counter += 1
    books_info.books[book_id] = {
        "title": title,
        "author": author,
        "copies_total": copies,
        "copies_available": copies
    }
    print("Book added successfully!")
    print("*" * 40)

# Search Books
def search_books():
    print("\nSearch by:")
    print("1. Title")
    print("2. Author")
    choice = input("Enter your choice (1-2): ").strip()
    if choice not in ['1', '2']:
        print("Invalid choice.")
        return
    keyword = input("Enter keyword to search: ").strip().lower()
    found = False
    for book_id, book in books_info.books.items():
        if (choice == '1' and keyword in book['title'].lower()) or \
           (choice == '2' and keyword in book['author'].lower()):
            found = True
            print(f"\nBOOK ID: {book_id}")
            print(f"TITLE: {book['title']}")
            print(f"AUTHOR: {book['author']}")
            print(f"STATUS: {'AVAILABLE' if book['copies_available'] > 0 else 'OUT OF STOCK'}")
            print("-" * 40)
    if not found:
        print("No matching books found.")

# Issue Books
def issue_books():
    print("\nAvailable Books:")
    for book_id, book in books_info.books.items():
        print(f"{book_id}: {book['title']} by {book['author']} (Available: {book['copies_available']})")
    book_id = input("Enter Book ID to issue: ").strip().upper()
    if book_id not in books_info.books:
        print("Invalid Book ID.")
        return
    book = books_info.books[book_id]
    if book['copies_available'] <= 0:
        print("Sorry, the book is currently out of stock.")
        return
    student_name = input("Enter student name: ").strip()
    if not student_name:
        print("Student name cannot be empty.")
        return
    issue_id = f"I{books_info.issued_counter:03}"
    books_info.issued_counter += 1
    books_info.issued_books[issue_id] = {
        "book_id": book_id,
        "student_name": student_name,
        "days_borrowed": 0,
        "returned": False
    }
    book['copies_available'] -= 1
    print(f"Book issued successfully! Issue ID: {issue_id} to {student_name}")
    print("*" * 40)

# Return Books
def return_books():
    student_name = input("Enter student name: ").strip().lower()
    student_issues = [
        (issue_id, record)
        for issue_id, record in books_info.issued_books.items()
        if record["student_name"].lower() == student_name and not record["returned"]
    ]
    if not student_issues:
        print(f"No unreturned books found form {student_name}.")
        return
    print("\nBooks issued to", student_name)
    for i, (issue_id, record) in enumerate(student_issues, 1):
        book_id = record["book_id"]
        title = books_info.books[book_id]["title"]
        print(f"{i}. {issue_id}: {title} (Borrowed for {record['days_borrowed']} days)")
    try:
        choice = int(input("Enter the number of the book to return: "))
        if not (1 <= choice <= len(student_issues)):
            raise ValueError
    except ValueError:
        print("Invalid choice.")
        return
    issue_id, record = student_issues[choice - 1]
    book_id = record["book_id"]
    fine = 0.0
    if record["days_borrowed"] > 14:
        fine = 2.0
    record["returned"] = True
    books_info.books[book_id]["copies_available"] += 1
    print(f"Book '{books_info.books[book_id]['title']}' returned successfully.")
    if fine > 0:
        print(f"A fine of ${fine:.2f} is applicable for late return.")
    print("*" * 40)

# Display Reports
def display_reports():
    print("\n--- LIBRARY REPORT ---")
    print("\nAvailable Books:")
    for book_id, book in books_info.books.items():
        if book["copies_available"] > 0:
            print(f"{book_id}: {book['title']} - Available: {book['copies_available']}")
    print("\nIssued Books:")
    for issue_id, record in books_info.issued_books.items():
        if not record["returned"]:
            book = books_info.books.get(record["book_id"], {})
            print(f"{issue_id}: {book.get('title', 'Unknown')} issued to {record['student_name']}")
    total_books = sum(book["copies_total"] for book in books_info.books.values())
    total_issued = sum(1 for record in books_info.issued_books.values() if not record["returned"])
    total_available = sum(book["copies_available"] for book in books_info.books.values())
    print("\nSummary:")
    print(f"Total books: {total_books}")
    print(f"Currently issued: {total_issued}")
    print(f"Available: {total_available}")
    print("*" * 40)

# Display All Books
def display_all_books():
    if not books_info.books:
        print("No books in the library.")
        return
    print("\nAll Books:")
    for book_id, book in books_info.books.items():
        status = "Available" if book["copies_available"] > 0 else "Out of Stock"
        print(f"{book_id}: {book['title']} by {book['author']} | Total: {book['copies_total']} | Available: {book['copies_available']} | Status: {status}")
        print("-" * 40)

