# CONTACT BOOK

contacts = {}
while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        contacts[name] = {
            "Phone": phone,
            "Email": email,
            "Address": address
        }

        print("Contact added successfully!")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts found.")
        else:
            print("\nContact List:")
            for name, details in contacts.items():
                print(f"\nName    : {name}")
                print(f"Phone   : {details['Phone']}")
                print(f"Email   : {details['Email']}")
                print(f"Address : {details['Address']}")

    elif choice == "3":
        search = input("Enter Name to search: ")

        if search in contacts:
            details = contacts[search]
            print("\nContact Found")
            print("Name    :", search)
            print("Phone   :", details["Phone"])
            print("Email   :", details["Email"])
            print("Address :", details["Address"])
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter Name to update: ")

        if name in contacts:
            contacts[name]["Phone"] = input("Enter New Phone: ")
            contacts[name]["Email"] = input("Enter New Email: ")
            contacts[name]["Address"] = input("Enter New Address: ")
            print("Contact updated successfully!")
        else:
            print("Contact not found.")

    elif choice == "5":
        name = input("Enter Name to delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice. Please try again.")