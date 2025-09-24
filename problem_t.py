"""
Problem: 4Sum (Hard)

Given an array `nums` of `n` integers, return an array of all the unique quadruplets `[nums[a], nums[b], nums[c], nums[d]]` such that they are distinct, and `nums[a] + nums[b] + nums[c] + nums[d] == target`.

Example:
Input: nums = [1, 0, -1, 0, -2, 2], target = 0
Output: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
"""

def solve(nums: list[int], target: int) -> list[list[int]]:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [1, 0, -1, 0, -2, 2]
target1 = 0
expected1 = [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
print(f"Test 1: nums={nums1}, target={target1}")
# Sorting the results for consistent comparison
got1 = sorted([sorted(q) for q in solve(nums1, target1) or []])
expected1 = sorted([sorted(q) for q in expected1])
print(f"Expected: {expected1}, Got: {got1}\n")

# Test Case 2
nums2 = [2, 2, 2, 2, 2]
target2 = 8
expected2 = [[2, 2, 2, 2]]
print(f"Test 2: nums={nums2}, target={target2}")
got2 = sorted([sorted(q) for q in solve(nums2, target2) or []])
expected2 = sorted([sorted(q) for q in expected2])
print(f"Expected: {expected2}, Got: {got2}\n")
