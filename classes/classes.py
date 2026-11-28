import csv 
from datetime import date, timedelta

class Book:
    """"" Class Book describes a book 
    Attributes: title: str, author: str, year: int, quantity: int, copies_owned: int
    Methods: ___init___, ___str___, availability, borrow_book, return_book, add_copies"""""

    def __init__(self, title, author, year, quantity, copies_owned):
        self.title = title
        self.author = author
        self.year = year
        self.quantity = quantity
        self.copies_owned = copies_owned 

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, Year: {self.year}, Available: {self.quantity}, Total copies owned: {self.copies_owned}"

    def availability(self):
        """ This function lets a member know whether the book is available or not"""

        if self.quantity > 0:
            return f"{self.title} is available for borrowing."
        else:
            return f"{self.title} is not available."    

    def borrow_book(self): 
        """ This function lets a member borrow a book if it's available and updates the number of copies left"""

        if self.quantity > 0:
            self.quantity -= 1
            return f"You have successfully borrowed {self.title}, there are {self.quantity} copies left"  
        else:
            return f"Sorry, {self.title} is not available for borrowing at the moment"

    def return_book(self):
        """ This function lets a member return a book and updates the number of copies left"""

        if self.quantity < self.copies_owned:
         self.quantity += 1
         return f"You have successfully returned {self.title}, there are {self.quantity} copies left"
        else:
         return f"All copies of {self.title} are already in the library, you cannot return it" 

    def add_copies(self, number_of_copies):
        """This function lets a librarian add more copies of a book to the library"""

        if number_of_copies <= 0:
            return f"The number you have entered is invalid"   

        else:
            self.quantity += number_of_copies
            self.copies_owned += number_of_copies 
            return f"You have successfully added {number_of_copies} copies of {self.title}. \n There are now {self.quantity} copies owned by the library"


class Member:
    """Class Member represents a registered member of the library 
    Attributes: member_id: int, full_name: str, email: str, borrowed_books: []
    Methods: __init__, __str__, borrow_book, return_book, view_borrowed_books, borrowed_any_books"""

    def __init__(self, member_id, full_name, email):
        self.member_id = member_id
        self.full_name = full_name
        self.email = email
        self.borrowed_books = []

    def __str__(self):
        return f"Member ID: {self.member_id}, Full Name: {self.full_name}, Email: {self.email}"    

    def borrow_book(self, book):
        """This function allows a member to borrow a book"""
        if book.quantity > 0:
            book.borrow_book()
            self.borrowed_books.append(book)
            return f"{self.full_name} successfully borrowed {book.title}"
        else: 
            return f"Sorry, {book.title} is not available in the library"

    def return_book(self, book):
        """This function allows a member to return a borrowed book"""    
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            return f"{self.full_name} successfully returned {book.title}"
        else:
            return f"{self.full_name} has not borrowed {book.title}"

    def view_borrowed_books(self):
       """This functions displays all books currently borrowed by a member"""
       if self.borrowed_books:
           for book in self.borrowed_books:
               print(book)
       else: 
           print(f"{self.full_name} has not borrowed any books")   

    def check_borrowed_books(self):
        """"This function checks whether a member has borrowed any books""" 
        return len(self.borrowed_books) > 0     

class Loan: 
    """Class Loan represents the transaction of borrowing a book
    Attributes: loan_id = int, member, book, borrow_date, due_date, status = str
    Methods: __init__, mark_as_returned, check_overdue, extend_due_date, check_loan_details"""    

    def __init__(self, loan_id, member, book):
        self.loan_id = loan_id
        self.member = member
        self.book = book
        self.borrow_date = date.today()
        self.due_date = self.borrow_date + timedelta(days = 14)
        self.status = "Active"

    def mark_returned(self):
        """This function marks a loan as returned""" 
        if self.status == "Active":
            self.status = "Returned"
            return f"{self.book.title} has been marked as returned"
        else:
            return f"{self.book.title} has already been returned"

    def check_overdue(self):
        """This checks whether a borrowed book/loan is overdue"""   
        if self.status == "Active" and date.today() > self.due_date:
            return True
        else:
            return False

    def extend_due_date(self, extra_days):
        """This function extends the due date of an active loan"""
        if self.status == "Active" and extra_days > 0:
            self.due_date += timedelta(days = extra_days)
            return f"Due date extended to {self.due_date}"
        else:
            return "The loan cannot be extended"

    def show_loan_details(self):
        """This function displays information about a loan"""
        print(f"Loan ID: {self.loan_id}")  
        print(f"Member: {self.member}")
        print(f"Book: {self.book}")
        print(f"Borrowed on: {self.borrow_date}")
        print(f"Due on: {self.due_date}") 
        print(f"Status: {self.status}")     


class Library:
    """Class Library manages the books, members and loans in the library
    Attributes: book: [], member: [], loan: []
    Methods: __init__, add_book, register_member, find_book, find_member, add_loan, return_book"""      
    
    def __init__ (self):
        self.books = []
        self.members = []
        self.loan = []

    def __str__(self):
        return f"The library contains {len(self.books)} books, {len(self.members)} members and {len(self.loan)} loans"    

    def add_book(self, book):
        """"This function adds a book to our library"""  
        self.books.append(book)
        return f"{book.title} has successfully been added to the library"

    def register_member(self, member):
        """This function registers a new member"""
        self.members.append(member)
        return f"{member.full_name} has successfully been registered"

    def find_book(self, title):
        """This function searches for a book by its title"""
        for book in self.books:
            if title.lower() in book.title.lower():
                return book
        return None

    def find_member(self, member_id):
        """This function searches for a member using their ID"""
        for member in self.members:
            if member.member_id == member_id: 
                return member
                
        return None

    def add_loan(self, loan):
        """This function stores a borrowing record"""
        self.loan.append(loan)
        return f"Loan {loan.loan_id} has successfully been recorded"    

    def return_book(self, member, book):
        """Thid function processes a book return and updates its borrowing record"""   
        if book not in member.borrowed_books:
            return f"{member.full_name} has not borrowed {book.title}"

        for loan in self.loan:
            if loan.member == member and loan.book == book and loan.status == "Active":
                member.return_book(book)
                loan.mark_returned()
                return f"{book.title} has been successfully returned"

        return "No active loan record has been found"    

    def save_books(self):
        """This saves the library books to a text file"""

        with open("data/books.txt", "w") as file:
            for book in self.books:
                file.write(f"{book.title}, {book.author}, {book.year}, {book.quantity}, {book.copies_owned}\n")

        print ("Books saved successfully!")        

    def read_books(self):
        """This reads the saved books from our text file"""   

        with open("data/books.txt", "r") as file:
            content = file.read()
            print(content)
              