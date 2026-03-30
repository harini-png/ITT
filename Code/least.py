strs = ["flower","flow"]
def longestCommonPrefix(strs):
    for word in strs:
        if word == "":
            return ""
    if len(strs) == 1:
        return strs[0]
    common_prefix = ""
    for j in range(len(strs[0])):
           for i in range(len(strs) - 1):
                      # Check if j is within bounds for both strings before comparing
                              if j >= len(strs[i]) or j >= len(strs[i+1]) or strs[i][j] != strs[i+1][j]:
                                             return strs[0][:j]
    j = 0
    Common = True
    while Common:
        for i in range(len(strs) - 1):
            if strs[i][j] != strs[i + 1][j]:
                Common = False
                break
        else:
            common_prefix += strs[0][j]
            j += 1
    return common_prefix
print(longestCommonPrefix(strs))