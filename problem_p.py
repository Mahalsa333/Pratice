"""
Problem: Find the Duplicate Number (Medium)

Given an array of integers `nums` containing `n + 1` integers where each integer is in the range `[1, n]` inclusive. There is only one repeated number in `nums`. Return this repeated number.

You must solve the problem without modifying the array `nums` and using only constant extra space.

Example:
Input: nums = [1, 3, 4, 2, 2]
Output: 2
"""

def solve(nums: list[int]) -> int:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [1, 3, 4, 2, 2]
expected1 = 2
print(f"Test 1: nums={nums1}")
print(f"Expected: {expected1}, Got: {solve(nums1)}\n")

# Test Case 2
nums2 = [3, 1, 3, 4, 2]
expected2 = 3
print(f"Test 2: nums={nums2}")
print(f"Expected: {expected2}, Got: {solve(nums2)}\n")
