"""
Problem: Shortest Unsorted Continuous Subarray (Medium)

Given an integer array `nums`, you need to find one continuous subarray that if you only sort this subarray in ascending order, then the whole array will be sorted in ascending order.

Return the length of the shortest such subarray.

Example:
Input: nums = [2, 6, 4, 8, 10, 9, 15]
Output: 5
Explanation: You need to sort [6, 4, 8, 10, 9].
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
nums1 = [2, 6, 4, 8, 10, 9, 15]
expected1 = 5
print(f"Test 1: nums={nums1}")
print(f"Expected: {expected1}, Got: {solve(nums1)}\n")

# Test Case 2
nums2 = [1, 2, 3, 4]
expected2 = 0
print(f"Test 2: nums={nums2}")
print(f"Expected: {expected2}, Got: {solve(nums2)}\n")
