from librarysystem import LibrarySystem
from book import Book
from borrower import Borrower

if __name__ == "__main__":
    lib = LibrarySystem()

    # Add Books
    book1 = Book("Python Basics", "Alice", "111", "Programming", 3)
    book2 = Book("Data Science", "Bob", "222", "Programming", 2)
    lib.add_book(book1)
    lib.add_book(book2)

    # Add Borrowers
    borrow1 = Borrower("John Doe", "9876543210", "M001")
    borrow2 = Borrower("Jane Roe", "8765432190", "M002")
    lib.add_borrower(borrow1)
    lib.add_borrower(borrow2)

    # Borrow Book
    lib.borrow_book("M001", "111", days=5)
    lib.show_availability()

    # Return Book
    lib.return_book("M001", "111")
    lib.show_availability()

    # Search Book
    lib.search_books("Python", by="title")
    lib.search_books("Bob", by="author")
    lib.search_books("Programming", by="genre")

    # Update and Remove Book
    lib.update_book("222", quantity=5)
    lib.remove_book("111")

    # Update and Remove Borrower
    lib.update_borrower("M001", contact="9999999999")
    lib.remove_borrower("M002")
