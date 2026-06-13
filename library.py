print("Library Management System")

library_inventory = []


print("1.Add books")
print("2.Search books")
print("3.Borrow")
print("4.Return books")

while True:
    option = int(input("Select your option : "))

    if option == 1:
        add_book = input("Add Books in library inventory : ")
        library_inventory.append(add_book)
        print("Books added successfully.")
    elif option == 2:
        for i in library_inventory:
            print(i)
            
        if len(library_inventory) == 0:
            print("Library Inventory Empty")
    elif option == 3:
        for i in library_inventory:
            print(i)

        search_books = input("Enter Book Name Here : ")

        if search_books in library_inventory:
            print("Book Found: ", search_books)
        else:
            print("Book not found!")
    elif option == 4:
        for i in library_inventory:
            print(i)

        borrow_books = input("Enter Book Name Here : ")

        if borrow_books in library_inventory:
            library_inventory.remove(borrow_books)
            print("Book Borrowed Successfully")
        else:
            print("Invalid Book Name")
    elif option == 5:
        return_book = input("Return Books in library inventory : ")
        library_inventory.append(return_book)
        print("Books return successfully.")
