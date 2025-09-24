"""
Problem: Move Zeroes (Easy)

Given an integer array `nums`, move all 0's to the end of it while maintaining the relative order of the non-zero elements.
Note that you must do this in-place without making a copy of the array.

Example:
Input: nums = [0, 1, 0, 3, 12]
Output: [1, 3, 12, 0, 0]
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
nums1 = [0, 1, 0, 3, 12]
expected1 = [1, 3, 12, 0, 0]
print(f"Test 1: nums={nums1}")
solve(nums1) # Modify in-place
print(f"Expected: {expected1}, Got: {nums1}\n")

# Test Case 2
nums2 = [0]
expected2 = [0]
print(f"Test 2: nums={nums2}")
solve(nums2) # Modify in-place
print(f"Expected: {expected2}, Got: {nums2}\n")
