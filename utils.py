import re

# Function to remove letters from a string, leaving only numbers
def remove_letters(s):
    return re.sub(r"[^0-9]", "", s)

# Function to remove double quotes from a string
def remove_double_quotes(input):
    return input.replace("\"", "")  