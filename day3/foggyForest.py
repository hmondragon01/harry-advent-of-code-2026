# Open the file in read mode
with open('input.txt', 'r') as file:
    # Read all lines into a list
    lines = file.readlines()

print(lines)