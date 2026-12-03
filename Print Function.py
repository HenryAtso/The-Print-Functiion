
# --- Calling the Built-In print() Function ---
# print() displays text and other values in the terminal.
print("Hello world!")


# --- Single vs. Double Quotes for Strings ---
# Strings can be wrapped in either single or double quotation marks.
print('Single-quoted string: Hello world!')
print("Double-quoted string: Hello world!")


# --- Passing Multiple Arguments with Commas ---
# Commas separate multiple arguments, and print() adds spaces automatically.
print("My favorite colors are", "blue", "green", "red")
print("Hello", "world!")


# --- Using F-Strings (Formatted String Literals) ---
# F-strings allow variables and expressions to be inserted directly into strings.
# Simply place the letter 'f' before the quotation mark and variables inside {}.

student_name = "Henry"
favorite_color = "blue"
student_age = 17

print(f"My name is {student_name}.")
print(f"My favorite color is {favorite_color}.")
print(f"I am {student_age} years old.")

# Combining multiple variables in one f-string.
print(f"My name is {student_name}, I am {student_age}, and my favorite color is {favorite_color}.")
