data=[1,2,1,0,2,2]

# 1. Sort the list (0s, then 1s, then 2s)
data.sort()
print(f"Sorted List: {data}")

# 2. Define the color mapping
color_map = {
    0: "blue",
    1: "pink",
    2: "black"
}

# 3. Print the values with their corresponding colors
print("Colors Mapping:")
for value in data:
    color = color_map.get(value)
    print(f"Value {value} is {color}")
