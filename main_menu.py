import function_library
# Main Menu
def main_menu():
    while True:
        print( "*" * 40)
        print("Welcome to the Library Management System")
        print("*"*40)
        print("1. Add Books")
        print("2. Search Books")
        print("3. Issue Books")
        print("4. Return Books")
        print("5. Display Reports")
        print("6. Display All Books")
        print("7. Exit")
        print("*" * 40)
        choice = input("Enter your choice (1-7): ").strip()
        try:
            choice = int(choice)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if choice == 1:
            function_library.add_Books()
        elif choice == 2:
            function_library.search_books()
        elif choice == 3:
            function_library.issue_books()
        elif choice == 4:
            function_library.return_books()
        elif choice == 5:
            function_library.display_reports()
        elif choice == 6:
            function_library.display_all_books()
        elif choice == 7:
            print("Thank you for using the Library System.")
            break
        else:
            print("Please enter a number between 1 and 7.")

main_menu()