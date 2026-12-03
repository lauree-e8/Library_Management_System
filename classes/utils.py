"""Functions to display the menu and get the user's choice"""

def display_menu():
    """Displays the library management system menu"""

    print("\n***WELCOME TO OUR LIBRARY***")
    print("\n1. View all books")
    print("2. Search for a book")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Add copies of a book")
    print("6. Add a new book")
    print("7. Exit")

def get_user_choice():
    """Asks the user to enter a menu choice"""  

    choice = input("Please choose an option 1-7: ")  
    return choice
