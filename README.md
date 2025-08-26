# File Read & Write Program with Error Handling

## Description
This Python program reads the content of a file, modifies the content (converts it to uppercase), and writes the modified content to a new file.  
It also includes error handling to manage cases where:
- The file does not exist
- The user does not have permission to read the file
- Other unexpected errors occur

## Features
- Prompts the user for a filename to read
- Converts the content of the file to **uppercase**
- Saves the modified content to a new file named `modified_<originalfilename>`
- Handles common file-related errors gracefully

## Usage

1. **Save the program** to a file, e.g., `file_modifier.py`.
2. **Create a sample text file** (e.g., `example.txt`) with some content.
3. **Run the program**:
   ```bash
   python file_modifier.py
