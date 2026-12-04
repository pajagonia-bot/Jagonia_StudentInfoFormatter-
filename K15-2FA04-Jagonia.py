# Version 2: Basic string formatting for Grade 8

# Ask for student details
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
section = input("Enter section: ")
favorite_subject = input("Enter favorite subject: ")

# Combine first and last name
full_name = first_name + " " + last_name

# Format the text using string methods
proper_name = full_name.title()
name_code = full_name.upper()
formatted_section = section.upper()
formatted_subject = favorite_subject.title()

# Count the letters in the first and last name (without the space)
character_count = len(first_name) + len(last_name)

# Display the formatted output
print("\nFormatted Output:")
print("Name:", proper_name)
print("Name Code:", name_code)
print("Section:", formatted_section)
print("Favorite Subject:", formatted_subject)
print("Character Count:", character_count)
