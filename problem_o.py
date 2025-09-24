"""
Problem: Trapping Rain Water (Hard)

Given `n` non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

Example:
Input: height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
Output: 6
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
h1 = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
expected1 = 6
print(f"Test 1: height={h1}")
print(f"Expected: {expected1}, Got: {solve(h1)}\n")

# Test Case 2
h2 = [4, 2, 0, 3, 2, 5]
expected2 = 9
print(f"Test 2: height={h2}")
print(f"Expected: {expected2}, Got: {solve(h2)}\n")
