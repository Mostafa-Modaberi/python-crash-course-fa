# ==========================================
# پاسخ تمرین 1
# ==========================================
print("\n=== 1 ===\n")
friends_a = {"Ali", "Sara", "Reza", "Mina"}
friends_b = {"Sara", "Hasan", "Mina", "Neda"}

print(f"Common: {friends_a & friends_b}")
print(f"All: {friends_a | friends_b}")
print(f"Only A: {friends_a - friends_b}")


# ==========================================
# پاسخ تمرین 2
# ==========================================
print("\n=== 2 ===\n")
prices = {"apple": 30, "banana": 20, "orange": 25}

fruit = input("Enter fruit: ").lower().strip()

if fruit in prices:
    print(f"Price: {prices[fruit]}")
else:
    print("Not available")


# ==========================================
# پاسخ تمرین چالشی 1
# ==========================================
print("\n=== 3 ===\n")
phonebook = {}

while True:
    print()
    print("1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter name: ").strip()
        number = input("Enter number: ").strip()

        phonebook[name] = number
        print("Contact saved")

    elif choice == "2":
        name = input("Enter name: ").strip()

        if name in phonebook:
            print(f"{name}: {phonebook[name]}")
        else:
            print("Not found")

    elif choice == "3":
        name = input("Enter name: ").strip()

        if name in phonebook:
            del phonebook[name]
            print("Contact deleted")
        else:
            print("Not found")

    elif choice == "4":
        if not phonebook:
            print("Phone book is empty")

        for name, number in phonebook.items():
            print(f"{name}: {number}")

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid option")
