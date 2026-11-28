"""This is the main function"""

from classes import Book, Member, Loan, Library 

def main():
    print("This is the main function")
    

    book_one = Book("Harry Potter and the Philosopher's Stone","J.K. Rowling", 1997, 4, 4)
    book_two = Book("King of Wrath", "Ana Huang", 2022, 2, 2)
    book_three = Book("A wrinkle in time", "Madeleine L'Engle", 1962, 1, 1)
    book_four = Book("Pride and Prejudice", "Jane Austen", 1813, 4, 4)

    my_library = Library()

    my_library.add_book(book_one)
    my_library.add_book(book_two)
    my_library.add_book(book_three)
    my_library.add_book(book_four)

    my_library.read_books()

    member_one = Member("001", "Serena Van Der Woodsen", "serenavdw@gmail.com" )
    member_two = Member("001", "Blair Waldorf", "Blairwaldorf@gmail.com")

    my_library.register_member(member_one)
    my_library.register_member(member_two)

    print(member_one.borrow_book(book_one))
    print(member_two.borrow_book(book_two))

    # member_one.view_borrowed_books()
    # print(member_one.check_borrowed_books())

    loan_one = Loan("001", member_one, book_one)
    my_library.add_loan(loan_one)

    loan_two = Loan("002", member_two, book_two)
    my_library.add_loan(loan_two)

    print(my_library.return_book(member_one, book_one))

    # print(book_one)
    loan_one.show_loan_details()
    loan_two.show_loan_details()

    while True:
        print("\nWelcome to our library!")
        print("1. View all books")
        print("2. Search for a book")
        print("3. Borrow a book")
        print("4. Return a book")
        print("5. Add copies of a book")
        print("6. Add a new book")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nList of all available books and copies in the library: ")

            for book in my_library:
                print(book)

        elif choice == "2":
            print("\nSearch for a book")

            search_choice = input("Enter the title of the book you wish to find: ")
            book_found = False             #detects whether the book has been found or not

            for book in my_library:
                if search_choice.lower() in book.title.lower():
                    book_found = True
                    print(book.availability())
                    break
            if not book_found:
                    print(f"Sorry, {search_choice} is not available in our library")

        elif choice == "3":
            print("\nBorrow a book")  

            borrow_choice = input("Enter the title of the book you wish to borrow: ")
            book_found = False                

            for book in my_library:                             
                if borrow_choice.lower() in book.title.lower():   
                    book_found = True
                    print(book.borrow_book())
                    break
            if not book_found:
                    print(f"Sorry, {borrow_choice} is not available in our library. \n You are welcome to search for another book!")      

        elif choice == "4":
            print("\nReturn a book")

            
            return_choice = input("Enter the title of the book you wish to return: ")
            book_found = False

            for book in my_library:                            
                if return_choice.lower() in book.title.lower():
                    book_found = True
                    print(book.return_book())
                    break
            if not book_found: 
                    print(f"Sorry, {return_choice} is not in our library.")

        elif choice == "5":
            print("\nAdd copies of a book")

            book_choice = input("Enter the title of the book you wish to add copies of: ")
            book_found = False

            for book in my_library.books:
                if book_choice.lower() in book.title.lower():
                    book_found = True

                    try: 
                        num_of_copies = int(input(f"How many copies of {book_choice} would you like to add?: ")) 
                    except ValueError: 
                        print("Invalid input. Please enter a whole number")
                        continue
                    print(book.add_copies(num_of_copies))
                    print(book)

                    break

            if not book_found: 
                 print(f"Sorry {book_choice} was not found in the library")    

        elif choice == "6":
            print("\nAdd a new book")

            title = input("Enter the title of the book you wish to add: ")
            author = input("Enter the first and last name of the author: ")
            year = int(input("Enter the year the book was published: "))
            quantity = int(input("Enter the number of copies: "))

            new_book = Book(title, author, year, quantity, quantity)

            my_library.append(new_book)

            print(f"\n{title} has successfully been added to out library!")
            print(new_book)

        elif choice == "7":
            my_library.save_books()
            print("\nThank you for visiting our library. Have a great day!")     
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 7")       


      
    
if __name__ == "__main__":
        
    main()    
    