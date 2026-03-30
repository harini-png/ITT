t = int(input())

for _ in range(t):
    # Read number of rows
    n = int(input())

    # Store the triangle as a list of lists
    triangle = []
    for i in range(n):
        row = list(map(int, input().split()))
        triangle.append(row)

    # Start from the second-to-last row and move upwards
    # We add the larger of the two numbers below to the current number
    for i in range(n - 2, -1, -1):
        for j in range(i + 1):
            # Update the current number with the best path from below
            below_left = triangle[i + 1][j]
            below_right = triangle[i + 1][j + 1]

            triangle[i][j] += max(below_left, below_right)

    # The top element now holds the maximum possible sum
    print(triangle[0][0])