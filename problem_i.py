"""
Problem: 3Sum Closest (Medium)

Given an integer array `nums` of length `n` and an integer `target`, find three integers in `nums` such that the sum is closest to `target`.

Return the sum of the three integers.

Example:
Input: nums = [-1, 2, 1, -4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).
"""

def solve(nums: list[int], target: int) -> int:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [-1, 2, 1, -4]
target1 = 1
expected1 = 2
print(f"Test 1: nums={nums1}, target={target1}")
print(f"Expected: {expected1}, Got: {solve(nums1, target1)}\n")

# Test Case 2
nums2 = [0, 0, 0]
target2 = 1
expected2 = 0
print(f"Test 2: nums={nums2}, target={target2}")
print(f"Expected: {expected2}, Got: {solve(nums2, target2)}\n")
