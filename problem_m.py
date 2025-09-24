"""
Problem: Backspace String Compare (Easy)

Given two strings `s` and `t`, return `True` if they are equal when both are typed into empty text editors. '#' means a backspace character.

Example:
Input: s = "ab#c", t = "ad#c"
Output: True
Explanation: Both s and t become "ac".
"""

def solve(s: str, t: str) -> bool:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
s1, t1 = "ab#c", "ad#c"
expected1 = True
print(f"Test 1: s='{s1}', t='{t1}'")
print(f"Expected: {expected1}, Got: {solve(s1, t1)}\n")

# Test Case 2
s2, t2 = "ab##", "c#d#"
expected2 = True
print(f"Test 2: s='{s2}', t='{t2}'")
print(f"Expected: {expected2}, Got: {solve(s2, t2)}\n")
