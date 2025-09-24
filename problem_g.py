"""
Problem: Container With Most Water (Medium)

You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `i`-th line are `(i, 0)` and `(i, height[i])`.

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Example:
Input: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49
"""

def solve(height: list[int]) -> int:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
h1 = [1, 8, 6, 2, 5, 4, 8, 3, 7]
expected1 = 49
print(f"Test 1: height={h1}")
print(f"Expected: {expected1}, Got: {solve(h1)}\n")

# Test Case 2
h2 = [1, 1]
expected2 = 1
print(f"Test 2: height={h2}")
print(f"Expected: {expected2}, Got: {solve(h2)}\n")
