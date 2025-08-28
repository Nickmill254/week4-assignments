

# File Read & Write Challenge 🖋️
def read_and_modify_file(input_file, output_file):
    try:
        # Open the input file in read mode
        with open(input_file, 'r') as file:
            content = file.read()

        # Modify the content (example: make all text uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        with open(output_file, 'w') as file:
            file.write(modified_content)

        print(f"Modified content has been saved to '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"Error: You do not have permission to read/write the file '{input_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


#Error Handling Lab 🧪
def user_file_handling():
    # Ask the user for a filename
    filename = input("Enter the name of the file you want to read: ")
    output_file = "modified_" + filename

    # Call the read and modify function
    read_and_modify_file(filename, output_file)


# Run the program
if __name__ == "__main__":
    user_file_handling()
