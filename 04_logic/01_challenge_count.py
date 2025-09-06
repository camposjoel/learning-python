
# my implementation
def check_is_balanced(text: str):
    text = text.lower()
    r_count = 0
    j_count = 0
    for character in text:
        if character == "r":
            r_count += 1
        if character == "j":
            j_count += 1
	
    return r_count == j_count

text_example = "Joel Campos"
result = check_is_balanced(text_example)
print(text_example, result)

# implementation using count method in string types
def check_is_balanced_better(text: str):
    text = text.lower()
    r_count = text.count("r")
    j_count = text.count("j")
    return r_count == j_count

text_example = "Joel Alfredo"
result = check_is_balanced_better(text_example)
print(text_example, result)