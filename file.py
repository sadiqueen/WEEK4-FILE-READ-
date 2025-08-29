def modify_file(input_filename, output_filename):
    """
    Reads content from input file, modifies it, 
    and writes the modified version to output file.
    """
    try:
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Example modification: make all text uppercase
        modified_content = content.upper()

        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to '{output_filename}' successfully!")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"Error: You don't have permission to read/write one of the files.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Ask user for filenames
input_file = input("Enter the name of the file to read: ")
output_file = input("Enter the name of the file to write to: ")

modify_file(input_file, output_file)
