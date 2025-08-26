def modify_content(content):
    # Example modification: convert text to uppercase
    return content.upper()

try:
    # Ask user for input file
    input_file = input("Enter the name of the file to read: ")

    # Try to read the file
    with open(input_file, "r") as file:
        content = file.read()

    # Modify the content
    modified_content = modify_content(content)

    # Write to a new file
    output_file = "modified_" + input_file
    with open(output_file, "w") as file:
        file.write(modified_content)

    print(f"File read successfully! Modified content saved to {output_file}")

except FileNotFoundError:
    print("Error: The file does not exist. Please check the filename and try again.")
except PermissionError:
    print("Error: You do not have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
