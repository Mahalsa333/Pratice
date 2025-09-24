"""
Problem: Reverse String (Easy)

Write a function that reverses a string. The input string is given as an array of characters `s`.
You must do this by modifying the input array in-place with O(1) extra memory.

Example:
Input: s = ["h", "e", "l", "l", "o"]
Output: ["o", "l", "l", "e", "h"]
"""

def solve(s: list[str]) -> None:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
s1 = ["h", "e", "l", "l", "o"]
expected1 = ["o", "l", "l", "e", "h"]
print(f"Test 1: s={s1}")
solve(s1) # Modify in-place
print(f"Expected: {expected1}, Got: {s1}\n")

# Test Case 2
s2 = ["H", "a", "n", "n", "a", "h"]
expected2 = ["h", "a", "n", "n", "a", "H"]
print(f"Test 2: s={s2}")
solve(s2) # Modify in-place
print(f"Expected: {expected2}, Got: {s2}\n")
