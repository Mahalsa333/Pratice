"""
Problem: Is Subsequence (Easy)

Given two strings `s` and `t`, return `True` if `s` is a subsequence of `t`, or `False` otherwise.

A subsequence is a new string that is formed from the original string by deleting some characters without disturbing the relative positions of the remaining characters.

Example:
Input: s = "abc", t = "ahbgdc"
Output: True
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
s1, t1 = "abc", "ahbgdc"
expected1 = True
print(f"Test 1: s='{s1}', t='{t1}'")
print(f"Expected: {expected1}, Got: {solve(s1, t1)}\n")

# Test Case 2
s2, t2 = "axc", "ahbgdc"
expected2 = False
print(f"Test 2: s='{s2}', t='{t2}'")
print(f"Expected: {expected2}, Got: {solve(s2, t2)}\n")
