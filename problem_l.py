"""
Problem: Boats to Save People (Medium)

You are given an array `people` where `people[i]` is the weight of the `i`-th person, and an infinite number of boats where each boat can carry a maximum weight of `limit`. Each boat carries at most two people at the same time, provided the sum of the weight of those people is at most `limit`.

Return the minimum number of boats to carry every given person.

Example:
Input: people = [3, 2, 2, 1], limit = 3
Output: 3
Explanation: 3 boats (1, 2), (2), (3)
"""

def solve(people: list[int], limit: int) -> int:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
p1 = [3, 2, 2, 1]
l1 = 3
expected1 = 3
print(f"Test 1: people={p1}, limit={l1}")
print(f"Expected: {expected1}, Got: {solve(p1, l1)}\n")

# Test Case 2
p2 = [1, 2]
l2 = 3
expected2 = 1
print(f"Test 2: people={p2}, limit={l2}")
print(f"Expected: {expected2}, Got: {solve(p2, l2)}\n")
