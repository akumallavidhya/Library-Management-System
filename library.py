import os
from datetime import datetime, timedelta
from colorama import Fore, Style, init

init(autoreset=True)

BOOKS_FILE = "books.txt"
ISSUED_FILE = "issued_books.txt"


def initialize_files():
    if not os.path.exists(BOOKS_FILE):
        open(BOOKS_FILE, "w").close()

    if not os.path.exists(ISSUED_FILE):
        open(ISSUED_FILE, "w").close()


def add_book():
    print(Fore.CYAN + "\nADD NEW BOOK")

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    category = input("Enter Category: ")
    isbn = input("Enter ISBN Number: ")

    with open(BOOKS_FILE, "a", encoding="utf-8") as file:
        file.write(
            f"{title}|{author}|{category}|{isbn}|Available\n"
        )

    print(Fore.GREEN + "Book Added Successfully!")


def view_books():
    print(Fore.YELLOW + "\nAVAILABLE BOOKS")

    try:
        with open(BOOKS_FILE, "r", encoding="utf-8") as file:
            books = file.readlines()

            if not books:
                print(Fore.RED + "No books available.")
                return

            for index, book in enumerate(books, start=1):
                title, author, category, isbn, status = \
                    book.strip().split("|")

                print(
                    f"\n{index}. Title     : {title}"
                    f"\n   Author    : {author}"
                    f"\n   Category  : {category}"
                    f"\n   ISBN      : {isbn}"
                    f"\n   Status    : {status}"
                )

    except FileNotFoundError:
        print(Fore.RED + "Books file not found.")


def search_book():
    keyword = input(
        "\nEnter Title, Author, or ISBN: "
    ).lower()

    found = False

    with open(BOOKS_FILE, "r", encoding="utf-8") as file:
        for book in file:

            if keyword in book.lower():

                title, author, category, isbn, status = \
                    book.strip().split("|")

                print(
                    f"\nTitle    : {title}"
                    f"\nAuthor   : {author}"
                    f"\nCategory : {category}"
                    f"\nISBN     : {isbn}"
                    f"\nStatus   : {status}"
                )

                found = True

    if not found:
        print(Fore.RED + "Book not found.")


def issue_book():

    book_title = input(
        "\nEnter Book Title to Issue: "
    )

    student_name = input(
        "Enter Student Name: "
    )

    updated_books = []
    issued = False

    with open(BOOKS_FILE, "r", encoding="utf-8") as file:

        for book in file:

            title, author, category, isbn, status = \
                book.strip().split("|")

            if title.lower() == book_title.lower() \
                    and status == "Available":

                due_date = (
                    datetime.now() +
                    timedelta(days=7)
                ).strftime("%Y-%m-%d")

                with open(
                    ISSUED_FILE,
                    "a",
                    encoding="utf-8"
                ) as issue_file:

                    issue_file.write(
                        f"{title}|{student_name}|"
                        f"{due_date}\n"
                    )

                updated_books.append(
                    f"{title}|{author}|{category}|"
                    f"{isbn}|Issued\n"
                )

                issued = True

            else:
                updated_books.append(book)

    with open(
        BOOKS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.writelines(updated_books)

    if issued:
        print(
            Fore.GREEN +
            f"Book Issued Successfully!"
        )
        print(
            Fore.YELLOW +
            f"Due Date: {due_date}"
        )
    else:
        print(
            Fore.RED +
            "Book not available."
        )


def return_book():

    book_title = input(
        "\nEnter Book Title to Return: "
    )

    updated_issued = []
    returned = False

    with open(
        ISSUED_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        for record in file:

            title, student, due_date = \
                record.strip().split("|")

            if title.lower() == \
                    book_title.lower():

                returned = True

                due = datetime.strptime(
                    due_date,
                    "%Y-%m-%d"
                )

                today = datetime.now()

                if today > due:

                    late_days = (
                        today - due
                    ).days

                    fine = late_days * 5

                    print(
                        Fore.RED +
                        f"Late Return!"
                    )
                    print(
                        Fore.RED +
                        f"Fine Amount: ₹{fine}"
                    )

            else:
                updated_issued.append(record)

    with open(
        ISSUED_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.writelines(updated_issued)

    updated_books = []

    with open(
        BOOKS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        for book in file:

            title, author, category, isbn, status = \
                book.strip().split("|")

            if title.lower() == \
                    book_title.lower():

                updated_books.append(
                    f"{title}|{author}|"
                    f"{category}|{isbn}|"
                    f"Available\n"
                )

            else:
                updated_books.append(book)

    with open(
        BOOKS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.writelines(updated_books)

    if returned:
        print(
            Fore.GREEN +
            "Book Returned Successfully!"
        )
    else:
        print(
            Fore.RED +
            "Issued record not found."
        )


def menu():

    initialize_files()

    while True:

        print(
            Fore.CYAN +
            "\n" + "=" * 50
        )
        print(
            Fore.GREEN +
            " LIBRARY MANAGEMENT SYSTEM "
        )
        print(
            Fore.CYAN +
            "=" * 50
        )

        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input(
            "\nEnter Choice: "
        )

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            print(
                Fore.YELLOW +
                "\nThank you for using "
                "Library Management System!"
            )
            break

        else:
            print(
                Fore.RED +
                "Invalid Choice."
            )


if __name__ == "__main__":
    menu()