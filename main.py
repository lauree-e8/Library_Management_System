"""For running the program"""

from classes import Book, Member, Loan, Library
from utils import display_menu, get_user_choice 


def main():
    print("This is the main function")
    

    book_one = Book("Harry Potter and the Philosopher's Stone",
                    "J.K. Rowling", 1997, 4, 4)
    book_two = Book("King of Wrath", "Ana Huang", 2022, 2, 2)
    book_three = Book("A Wrinkle in Time", "Madeleine L'Engle", 1962, 1, 1)
    book_four = Book("Pride and Prejudice", "Jane Austen", 1813, 4, 4)

    my_library = Library()

    my_library.add_book(book_one)
    my_library.add_book(book_two)
    my_library.add_book(book_three)
    my_library.add_book(book_four)


    member_one = Member(1, "Serena V.D. Woodsen", "serenavdw@gmail.com")
    member_two = Member(2, "Blair Waldorf", "Blairwaldorf@gmail.com")

    my_library.register_member(member_one)
    my_library.register_member(member_two)

    loan_number = 1


    while True:

        display_menu()
        choice = get_user_choice(
        )

        if choice == "1":
            print("\nList of all available books and copies in the library: ")

            for book in my_library.books:
                print(book)

        elif choice == "2":
            print("\nSearch for a book")

            search_choice = input(
                 "Enter the title of the book you wish to find: ")  

            book = my_library.find_book(search_choice)

            if book:
                 print(book.availability())

            else:
                 print(f"Sorry, {search_choice} is not available "
                       "in our library")

        elif choice == "3":
            print("\nBorrow a book")  

            member_id = int(input("Enter your member ID: "))   
            member = my_library.find_member(member_id)

            if member is None:
                print("Member not found")
                continue    

            borrow_choice = input(
                "Enter the title of the book you wish to borrow: ")

            book = my_library.find_book(borrow_choice)

            if book is None:
                print(f"Sorry, {borrow_choice} is not available."
                      "\nYou are welcome to search for another book!")
                continue

            if book.quantity > 0:
                print(member.borrow_book(book))

                loan = Loan(loan_number, member, book)
                my_library.add_loan(loan)
                loan_number += 1
            else:
                print(member.borrow_book(book))

        elif choice == "4":
            print("\nReturn a book")

            member_id = int(input("Enter your member ID: "))
            member = my_library.find_member(member_id)

            if member is None:
                print("Member not found")
                continue

            return_choice = input(
            "Enter the title of the book you wish to return: ")

            book = my_library.find_book(return_choice)

            if book is None:
                print(f"Sorry, {return_choice} was not found in the library")
                continue

            print(my_library.return_book(member, book))

        elif choice == "5":
            print("\nAdd copies of a book")

            book_choice = input(
                "Enter the title of the book you wish to add copies of: ")

            book = my_library.find_book(book_choice)

            if book is None:
                print(f"Sorry, {book_choice} was not found in our library")
                continue

            try: 
                num_of_copies = int(input(
                    f"How many copies of {book_choice} would you like to add?: ")) 
                
            except ValueError: 
                print("Invalid input. Please enter a whole number")
                continue

            print(book.add_copies(num_of_copies))
            print(book)  

        elif choice == "6":
            print("\nAdd a new book")

            title = input("Enter the title of the book you wish to add: ")

            book_exists = False
            for book in my_library.books:
                if book.title.lower() == title.lower():
                    book_exists = True
                    break

            if book_exists:
                    print(f"{title} already exists in the library")
                    continue

            author = input("Enter the first and last name of the author: ")

            try:
                year = int(input("Enter the year the book was published: "))
                quantity = int(input("Enter the number of copies: "))

            except ValueError:
                print("Invalid input. Please enter whole numbers")
                continue

            if quantity <= 0:
                print("The number of copies must be greater than 0")
                continue

            new_book = Book(title, author, year, quantity, quantity)

            my_library.add_book(new_book)

            print(f"\n{title} has successfully been added to our library!")
            print(new_book)

        elif choice == "7":
            my_library.save_books()

            print("\nThank you for visiting our library. Have a great day!")     
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 7")       


if __name__ == "__main__":
    main()    
    