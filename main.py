from menu import show_menu
<<<<<<< HEAD
from storage import add_item, get_items, update_item, delete_item, search_item
=======
from storage import add_item, get_items
>>>>>>> 9c2b37bbd5180711fbcbbbd9d2ab8116a0b66d99

while True:
    show_menu()
    choice = input("Choose: ")

    if choice == "1":
        name = input("Enter item name: ")
        add_item(name)
        print("Item added")

    elif choice == "2":
        print(get_items())

    elif choice == "3":
        print("Bye 👋")
        break

    else:
        print("Wrong choice")
