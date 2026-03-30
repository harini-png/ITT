
def longestCommonPrefix(strs):
    if not strs: return ""
    for word in strs:
        if word == "": return ""
    if len(strs) == 1: return strs[0]

    # Use the first word as a reference
    for j in range(len(strs[0])):
        char = strs[0][j]
        for i in range(1, len(strs)):
            # If current index is out of bounds for any word or chars don't match
            if j == len(strs[i]) or strs[i][j] != char:
                return strs[0][:j]

    # If the loop finishes, the entire first word is the common prefix
    return strs[0]

strs = ["flower", "flow"]
print(longestCommonPrefix(strs)) # Output: "flow"