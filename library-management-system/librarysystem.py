import datetime

class LibrarySystem:
    def __init__(self):
        self.books = {}
        self.borrowers = {}
        self.borrowed_books = {}

    # Book Management
    def add_book(self, book):
        self.books[book.isbn] = book
        print(f"Book '{book.title}' added.")

    def update_book(self, isbn, title=None, author=None, genre=None, quantity=None):
        book = self.books.get(isbn)
        if book:
            if title:
                book.title = title
            if author:
                book.author = author
            if genre:
                book.genre = genre
            if quantity is not None:
                book.quantity = quantity
            print(f"Book {isbn} updated.")
        else:
            print("Book not found.")

    def remove_book(self, isbn):
        if isbn in self.books:
            del self.books[isbn]
            print(f"Book {isbn} removed.")
        else:
            print("Book not found.")

    # Borrower Management
    def add_borrower(self, borrower):
        self.borrowers[borrower.member_id] = borrower
        print(f"Borrower '{borrower.name}' added.")

    def update_borrower(self, member_id, name=None, contact=None):
        borrower = self.borrowers.get(member_id)
        if borrower:
            if name:
                borrower.name = name
            if contact:
                borrower.contact = contact
            print(f"Borrower {member_id} updated.")
        else:
            print("Borrower not found.")

    def remove_borrower(self, member_id):
        if member_id in self.borrowers:
            del self.borrowers[member_id]
            print(f"Borrower {member_id} removed.")
        else:
            print("Borrower not found.")

    # Borrow and Return
    def borrow_book(self, member_id, isbn, days=7):
        borrower = self.borrowers.get(member_id)
        book = self.books.get(isbn)
        if borrower and book and book.quantity > 0:
            due_date = datetime.date.today() + datetime.timedelta(days=days)
            self.borrowed_books.setdefault(member_id, []).append((isbn, due_date))
            book.quantity -= 1
            print(f"Book {isbn} borrowed by {member_id}, due on {due_date}.")
        else:
            print("Cannot borrow: Borrower or Book not found, or Book out of stock.")

    def return_book(self, member_id, isbn):
        book = self.books.get(isbn)
        if member_id in self.borrowed_books:
            for borrow in self.borrowed_books[member_id]:
                if borrow[0] == isbn:
                    self.borrowed_books[member_id].remove(borrow)
                    book.quantity += 1
                    print(f"Book {isbn} returned by {member_id}.")
                    break
            else:
                print("No such borrowing record found.")
        else:
            print("No borrowed books for this member.")

    # Search and Availability
    def search_books(self, query, by="title"):
        results = []
        for book in self.books.values():
            if by == "title" and query.lower() in book.title.lower():
                results.append(book)
            elif by == "author" and query.lower() in book.author.lower():
                results.append(book)
            elif by == "genre" and query.lower() in book.genre.lower():
                results.append(book)
        print(f"Search Results ({by}: {query}):")
        for b in results:
            print(b)

    def show_availability(self):
        print("Book Availability:")
        for book in self.books.values():
            print(f"{book.title}: {book.quantity} copies available.")
