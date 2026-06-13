contact_book = []

print("Contact Book apps")
print("-----------------")

print("Add Contact")
print("Search Contact")
print("Update Contact")
print("Delete Contact")

while True:

    option = int(input("Enter your option: "))

    if option == 1:
        add_contact = int(input("Add your number: "))
        contact_book.append(add_contact)
        print("Contact Added Successfully in Phonebook")
    elif option == 2:
        for i in contact_book:
            print("Contact: ",i)
    elif option == 3:
        search = int(input("Enter your number: "))
        if search in contact_book:
            print("Here Is Your Number: ", search)
    elif option == 4:
        for i in contact_book:
            print(i)
        old_number = int(input("Enter number to update "))
        new_number = int(input("Enter new number: "))

        if old_number in contact_book:
            index = contact_book.index(old_number)
            contact_book[index] = new_number
            print("Number Update Successfully")
        else:
            print("Number not found")
    elif option == 5:
        for i in contact_book:
            print(i)
        deletes_number = int(input("Enter your number for delete: "))
        if deletes_number in contact_book:
            indexs = contact_book.index(deletes_number)
            contact_book.pop(indexs)
            print("Number Deleted Successfully")
    else:
        print("Invalid Number Input")
            
