# Function to read a file, modify its contents, and write it to a new file
def read_and_modify_file(outerbank.txt, myfile.txt):
    try:
        # Open the input file in read mode
        with open(outerbank.txt, 'r') as file:
            # Read the contents of the file
            content = file.read()

        # Modify the content (for example, convert all text to uppercase)
        modified_content = content.upper()

        # Write the modified content to the output file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        
        print(f"File has been successfully modified and saved as {output_filename}")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except IOError:
        print(f"Error: There was an issue reading or writing the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Main function to ask the user for a filename
def main():
    input_filename = input("Enter the name of the input file (with extension): ")
    output_filename = input("Enter the name of the output file (with extension): ")
    
    # Call the function to read, modify, and write the file
    read_and_modify_file(input_filename, output_filename)

# Run the main function
if __name__ == "__main__":
    main()
