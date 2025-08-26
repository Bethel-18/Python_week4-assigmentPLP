# Part 1: File Read & Write
with open("input.txt", "r") as infile:
    content = infile.read()

modified_content = content.upper()

with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read and modified version saved as 'output.txt'")

# Part 2: Error Handling
filename = input("\nEnter the filename you want to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("\nFile content:\n")
        print(content)

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
