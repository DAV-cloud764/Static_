# file: file_handling_program.py

def write_to_file(filename):
    text = input("Enter text to write to the file: ")
    with open(filename, "w") as file:
        file.write(text)
    print("Data written successfully.\n")


def append_to_file(filename):
    text = input("Enter text to append to the file: ")
    with open(filename, "a") as file:
        file.write("\n" + text)
    print("Data appended successfully.\n")


def read_from_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
            print("\n--- File Content ---")
            print(content)
            print("--------------------\n")
    except FileNotFoundError:
        print("File does not exist.\n")


def main():
    filename = r"D:\python\br\data.txt"

    while True:
        print("FILE HANDLING MENU")
        print("1. Write to file")
        print("2. Append to file")
        print("3. Read file")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            write_to_file(filename)
        elif choice == "2":
            append_to_file(filename)
        elif choice == "3":
            read_from_file(filename)
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
