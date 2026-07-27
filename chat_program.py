# Chat Application Using List

chat = []

while True:
    print("\n========== Chat Application ==========")
    print("1. Send Message")
    print("2. View Chat History")
    print("3. Update Message")
    print("4. Delete Message")
    print("5. Search Message")
    print("6. Total Messages")
    print("7. Clear Chat History")
    print("8. Exit")

    choice = input("Enter your choice: ")

    # 1. Send Message
    if choice == "1":
        msg = input("Enter Message: ")
        chat.append(msg)
        print("Message Sent Successfully!")

    # 2. View Chat History
    elif choice == "2":
        if len(chat) == 0:
            print("No Messages Found!")
        else:
            print("\n----- Chat History -----")
            for i in range(len(chat)):
                print(i + 1, ".", chat[i])

    # 3. Update Message
    elif choice == "3":
        if len(chat) == 0:
            print("No Messages to Update!")
        else:
            for i in range(len(chat)):
                print(i + 1, ".", chat[i])

            n = int(input("Enter Message Number: "))

            if n >= 1 and n <= len(chat):
                new_msg = input("Enter New Message: ")
                chat[n - 1] = new_msg
                print("Message Updated Successfully!")
            else:
                print("Invalid Message Number!")

    # 4. Delete Message
    elif choice == "4":
        if len(chat) == 0:
            print("No Messages to Delete!")
        else:
            for i in range(len(chat)):
                print(i + 1, ".", chat[i])

            n = int(input("Enter Message Number: "))

            if n >= 1 and n <= len(chat):
                chat.pop(n - 1)
                print("Message Deleted Successfully!")
            else:
                print("Invalid Message Number!")

    # 5. Search Message
    elif choice == "5":
        if len(chat) == 0:
            print("No Messages Available!")
        else:
            msg = input("Enter Message to Search: ")

            if msg in chat:
                print("Message Found at Position:", chat.index(msg) + 1)
            else:
                print("Message Not Found!")

    # 6. Total Messages
    elif choice == "6":
        print("Total Messages:", len(chat))

    # 7. Clear Chat History
    elif choice == "7":
        chat.clear()
        print("Chat History Cleared!")

    # 8. Exit
    elif choice == "8":
        print("Thank You!")
        break

    # Invalid Choice
    else:
        print("Invalid Choice! Please Try Again.")
