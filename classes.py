from datetime import date, timedelta


class Book:
    """ Class Book represents a book in our library
    Attributes: 
        title: The title of the book
        author: Author of the book
        year: Year of publication
        quantity: The number of copies currently available
        copies_owned: The number of copies owned by our library
    Methods: ___init___, ___str___, availability, 
        borrow_book, return_book, add_copies"""

    def __init__(self, title, author, year, quantity, copies_owned):

        self.title = title
        self.author = author
        self.year = year
        self.quantity = quantity
        self.copies_owned = copies_owned

    def __str__(self):

        return (
            f"Title: {self.title}, Author: {self.author},"
            f"Year: {self.year}, Available: {self.quantity},"
            f"Total copies owned: {self.copies_owned}")

    def availability(self):
        """Checks whether the book is available for borrowing"""

        if self.quantity > 0:
            return f"{self.title} is available for borrowing."
       
        return f"{self.title} is not available."    

    def borrow_book(self):
        """Reduces the number of copies left when a book is borrowed"""

        if self.quantity > 0:
            self.quantity -= 1
            return (f"You have successfully borrowed {self.title}," 
                   f"there are {self.quantity} copies left")
        
        return f"Sorry, {self.title} is not available at the moment"

    def return_book(self):
        """Increases the number of copies available when a book is returned"""

        if self.quantity < self.copies_owned:
            self.quantity += 1
            return (f"You have successfully returned {self.title},"
                    f" there are {self.quantity} copies left")
        
        return (f"All copies of {self.title} are already in the library,"
                f" you cannot return it")

    def add_copies(self, number_of_copies):
        """Adds more copies of a book to the library"""

        if number_of_copies <= 0:
            return "The number you have entered is invalid"   

        self.quantity += number_of_copies
        self.copies_owned += number_of_copies 
        return (f"You have successfully added {number_of_copies} "
                f"copies of {self.title}.\n"
                    f"There are now {self.copies_owned} copies owned "
                    "by the library")


class Member:
    """Class Member represents a registered member of the library
    Attributes: 
        member_id: A member's unique identification number
        full_name: The member's first and last name
        email: The member's email address
        borrowed_books: A list of books borrowed by a member
    Methods: __init__, __str__, borrow_book, return_book, 
        view_borrowed_books, borrowed_any_books"""

    def __init__(self, member_id, full_name, email):

        self.member_id = member_id
        self.full_name = full_name
        self.email = email
        self.borrowed_books = []

    def __str__(self):

        return (f"Member ID: {self.member_id}, Full Name: {self.full_name},"
                f" Email: {self.email}")    

    def borrow_book(self, book):
        """Allows a member to borrow an available book"""

        if book.quantity <= 0:
            return f"Sorry, {book.title} is not available for borrowing"
        
        book.borrow_book()
        self.borrowed_books.append(book)
        return f"{self.full_name} successfully borrowed {book.title}"
         

    def return_book(self, book):
        """Allows a member to return a borrowed book"""

        if book not in self.borrowed_books:
            return f"{self.full_name} has not borrowed {book.title}"
        
        book.return_book()
        self.borrowed_books.remove(book)
        return f"{self.full_name} successfully returned {book.title}"
        
        

    def view_borrowed_books(self):
       """Displays all books currently borrowed by a member"""

       if self.borrowed_books:
            for book in self.borrowed_books:
                print(book)
       
            else:
                print(f"{self.full_name} has not borrowed any books")   

    def check_borrowed_books(self):
        """Checks whether a member has borrowed any books"""

        return len(self.borrowed_books) > 0


class Loan:
    """Class Loan represents the transaction of borrowing a book
    Attributes: 
        loan_id: Unique identification number of a loan
        member: The member who borrowed the book 
        book: The book that was borrowed 
        borrow_date: The date the book was borrowed 
        due_date: The date the book must be returned
        status: The current status of the loan
    Methods: __init__, __str__, mark_returned, 
        check_overdue, extend_due_date, show_loan_details"""    

    def __init__(self, loan_id, member, book):

        self.loan_id = loan_id
        self.member = member
        self.book = book
        self.borrow_date = date.today()
        self.due_date = self.borrow_date + timedelta(days=14)
        self.status = "Active"

    def __str__(self):

        return (f"Loan ID: {self.loan_id}\n" 
                f"Member: {self.member}\n"
                f"Book: {self.book}\n"
                f"Borrowed on: {self.borrow_date}\n"
                f"Due on: {self.due_date}\n"
                f"Status: {self.status}") 
    
    def mark_returned(self):
        """Marks a loan as returned"""

        if self.status == "Active":
            self.status = "Returned"
            return f"{self.book.title} has been marked as returned"
        
        return f"{self.book.title} has already been returned"

    def check_overdue(self):
        """Checks whether an active loan is overdue"""

        if self.status == "Active" and date.today() > self.due_date:
            return True
        
        return False

    def extend_due_date(self, extra_days):
        """Extends the due date of an active loan"""

        if self.status == "Active" and extra_days > 0:
            self.due_date += timedelta(days=extra_days)
            return f"Due date extended to {self.due_date}"
        
        return "The loan cannot be extended"

    def show_loan_details(self):
        """Displays information about a loan"""

        print(self)    


class Library:
    """Class Library manages the books, members and loans in the library
    Attributes: 
        book: A list of all the books in our library, 
        member: A list of the registered members in our library, 
        loan: A list of all loan records
    Methods: __init__, add_book, register_member, 
        find_book, find_member, add_loan, return_book, save_books, read_books"""      
    
    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []

    def __str__(self):
        return (f"The library contains {len(self.books)} books,"
                f"{len(self.members)} members and {len(self.loans)} loans") 

    def add_book(self, book):
        """Adds a book to our library"""

        self.books.append(book)
        return f"{book.title} has successfully been added to the library"

    def register_member(self, member):
        """Registers a new member"""

        self.members.append(member)
        return f"{member.full_name} has successfully been registered"

    def find_book(self, title):
        """Searches for a book by its title"""

        for book in self.books:
            if title.lower() in book.title.lower():
                return book
            
        return None

    def find_member(self, member_id):
        """Searches for a member using their ID"""

        for member in self.members:
            if member.member_id == member_id:
                return member
                
        return None

    def add_loan(self, loan):
        """Stores a borrowing record in our library"""

        self.loans.append(loan)
        return f"Loan {loan.loan_id} has successfully been recorded"   

    def return_book(self, member, book):
        """Processes a book return and updates its borrowing record"""

        if book not in member.borrowed_books:
            return f"{member.full_name} has not borrowed {book.title}"

        for loan in self.loans:
            if (loan.member == member 
                and loan.book == book and loan.status == "Active"):

                member.return_book(book)
                loan.mark_returned()
                return f"{book.title} has been successfully returned"

        return "No active loan record has been found"    

    def save_books(self):
        """Saves the library books to a text file"""

        with open("data/books.txt", "w") as file:
            for book in self.books:
                file.write(f"{book.title}, {book.author}, {book.year},"
                            f" {book.quantity}, {book.copies_owned}\n")

        print ("Books saved successfully!")        

    def read_books(self):
        """Displays the saved books from our text file"""   

        with open("data/books.txt", "r") as file:
            result = file.read()
            print(result)
              