file_name = input("Enter file name: ")

with open(file_name, "w") as file:
    file.write("This is a new file created using Python.")

print("File created successfully!")
