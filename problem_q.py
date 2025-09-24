"""
Problem: Partition Labels (Medium)

You are given a string `s`. We want to partition the string into as many parts as possible so that each letter appears in at most one part.

Return a list of integers representing the size of these parts.

Example:
Input: s = "ababcbacadefegdehijhklij"
Output: [9, 7, 8]
"""

def solve(s: str) -> list[int]:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
s1 = "ababcbacadefegdehijhklij"
expected1 = [9, 7, 8]
print(f"Test 1: s='{s1}'")
print(f"Expected: {expected1}, Got: {solve(s1)}\n")

# Test Case 2
s2 = "eccbbbbdec"
expected2 = [10]
print(f"Test 2: s='{s2}'")
print(f"Expected: {expected2}, Got: {solve(s2)}\n")
