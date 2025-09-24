"""
Problem: 3Sum (Medium)

Given an integer array `nums`, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, and `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

Notice that the solution set must not contain duplicate triplets.

Example:
Input: nums = [-1, 0, 1, 2, -1, -4]
Output: [[-1, -1, 2], [-1, 0, 1]]
"""

def solve(nums: list[int]) -> list[list[int]]:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [-1, 0, 1, 2, -1, -4]
expected1 = [[-1, -1, 2], [-1, 0, 1]]
print(f"Test 1: nums={nums1}")
print(f"Expected: {expected1}, Got: {solve(nums1)}\n")

# Test Case 2
nums2 = [0, 0, 0]
expected2 = [[0, 0, 0]]
print(f"Test 2: nums={nums2}")
print(f"Expected: {expected2}, Got: {solve(nums2)}\n")
