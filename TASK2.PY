

# fh = "output.txt"

# # Take user input
# data = input("Enter a number: ")

# # Write data to file
# with open(fh, "w") as file:
#     file.write(f"User entered: {data}\n")

# # Append additional data
# with open(fh, "a") as file:
#     file.write("This is appended data.\n")

# # Read and display final content
# print("\nFinal content of the file:")
# with open(fh, "r") as file:
#     for line in file:
#         print(line.strip())
# Task 2: Write and Append Data to a File

fh = "output.txt"

# Take input to write
text = input("Enter text to write to the file: ")

with open(fh, "w") as file:
    file.write(text + "\n")

print(f"Data successfully written to {fh}.")

# Take input to append
append_text = input("\nEnter additional text to append: ")

with open(fh, "a") as file:
    file.write(append_text + "\n")

print("Data successfully appended.")

# Read and display final content
print(f"\nFinal content of {fh}:")
with open(fh, "r") as file:
    for line in file:
        print(line.strip())
