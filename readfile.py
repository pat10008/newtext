def read_and_modify_file():
    filename = input("Enter the filename to read from: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("\nOriginal content read successfully.")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except IOError:
        print(f"Error: Could not read the file '{filename}'.")
        return

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Create a new filename for the output
    new_filename = "modified_" + filename

    try:
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
            print(f"\nModified content written to '{new_filename}' successfully.")
    except IOError:
        print(f"Error: Could not write to the file '{new_filename}'.")

# Run the function
read_and_modify_file()
