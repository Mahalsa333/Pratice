"""
Problem: Sort Colors (Medium)

Given an array `nums` with `n` objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

Example:
Input: nums = [2, 0, 2, 1, 1, 0]
Output: [0, 0, 1, 1, 2, 2]
"""

def solve(nums: list[int]) -> None:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [2, 0, 2, 1, 1, 0]
expected1 = [0, 0, 1, 1, 2, 2]
print(f"Test 1: nums={nums1}")
solve(nums1) # Modify in-place
print(f"Expected: {expected1}, Got: {nums1}\n")

# Test Case 2
nums2 = [2, 0, 1]
expected2 = [0, 1, 2]
print(f"Test 2: nums={nums2}")
solve(nums2) # Modify in-place
print(f"Expected: {expected2}, Got: {nums2}\n")
