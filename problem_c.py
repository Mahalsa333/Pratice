"""
Problem: Squares of a Sorted Array (Easy)

Given an integer array `nums` sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

Example:
Input: nums = [-4, -1, 0, 3, 10]
Output: [0, 1, 9, 16, 100]
Explanation: After squaring, the array becomes [16, 1, 0, 9, 100]. After sorting, it becomes [0, 1, 9, 16, 100].
(Challenge: Solve it in O(n) time)
"""

def solve(nums: list[int]) -> list[int]:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [-4, -1, 0, 3, 10]
expected1 = [0, 1, 9, 16, 100]
print(f"Test 1: nums={nums1}")
print(f"Expected: {expected1}, Got: {solve(nums1)}\n")

# Test Case 2
nums2 = [-7, -3, 2, 3, 11]
expected2 = [4, 9, 9, 49, 121]
print(f"Test 2: nums={nums2}")
print(f"Expected: {expected2}, Got: {solve(nums2)}\n")
