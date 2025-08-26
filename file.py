# File Read and Write Program (Beginner Version)

# ask the user for a file name
filename = input("Enter the file name: ")

try:
    # open the file and read it
    file = open(filename, "r")
    content = file.read()
    file.close()

    # modify the content (make it uppercase)
    modified = content.upper()

    # make a new file name
    new_filename = "modified_" + filename

    # write the modified content to a new file
    new_file = open(new_filename, "w")
    new_file.write(modified)
    new_file.close()

    print("Done! Your new file is saved as:", new_filename)

# handle errors
except FileNotFoundError:
    print("The file was not found. Please check the name.")
except:
    print("Something went wrong.")
