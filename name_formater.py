# Ask for a full name (the user may type extra spaces and small letters). Remove the spaces at both ends, 
# then print the name in title case and in capitals, the number of letters (without spaces), the first initial, 
# how many times the letter a appears, and a username made by replacing spaces with underscores and adding @college.edu.np.

name = input("Enter your full name: ")

#  spaces haru laii hatauna from both ends
name = name.strip()

#  Print in Title Case and Capitals
print("Title case:", name.title())
print("Capitals:", name.upper())

#  Count letters without spaces
no_space = name.replace(" ", "")
print("Number of letters:", len(no_space))

#  first initial ko lagii
first_letter = name[0]
print("First initial:", first_letter.upper())

# Count how many times 'a' appears
small_name = name.lower()
print("Count of a:", small_name.count("a"))

username = small_name.replace(" ", "_") + "@college.edu.np"
print("Username:", username)
