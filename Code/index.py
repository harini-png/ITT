def custom_find_index(haystack, needle):
    """
    Finds the index of the first occurrence of a substring in a string.

    Args:
        haystack (str): The main string to search within.
        needle (str): The substring to search for.

    Returns:
        int: The index of the first occurrence, or -1 if not found.
    """
    # Check for an empty needle first
    if not needle:
        return 0

    # Iterate through each possible starting index for the needle in the haystack
    for i in range(len(haystack) - len(needle) + 1):
        # Check if the substring of the haystack starting at index i
        # matches the entire needle
        if haystack[i:i+len(needle)] == needle:
            return i # Return the index of the first match

    # If the loop finishes without finding a match, return -1
    return -1

# --- Example Usage ---
main_string = "Hello, world! Welcome to Python programming."
substring1 = "world"
substring2 = "Python"
substring3 = "Java" # Not in the string

print(f"'{substring1}' found at index: {custom_find_index(main_strng, substring1)}")
print(f"'{substring2}' found at index: {custom_find_index(main_string, substring2)}")
print(f"'{substring3}' found at index: {custom_find_index(main_str