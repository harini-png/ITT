def chunk_list(data, size):
    """Helper function to split a list into chunks of a specified size."""
    return [data[i:i + size] for i in range(0, len(data), size)]

def separate_and_quadruple(numbers):
    """Separates numbers into positive/negative lists and groups them into quadruples."""
    # Separate positive and negative numbers (0 is considered positive here)
    positive_nums = [num for num in numbers if num >= 0]
    negative_nums = [num for num in numbers if num < 0]

    # Group the separated numbers into quadruples (groups of 4)
    positive_quadruples = chunk_list(positive_nums, 4)
    negative_quadruples = chunk_list(negative_nums, 4)

    return {
        "positive_quadruples": positive_quadruples,
        "negative_quadruples": negative_quadruples
    }

# Example Usage:
data_array = [1, -2, 3, -4, 5, 6, -7, 8, 9, 10, -11, 12, -13, -14, 15, -16, 17]
result = separate_and_quadruple(data_array)

print("Positive Quadruples:", result["positive_quadruples"])
print("Negative Quadruples:", result["negative_quadruples"])
