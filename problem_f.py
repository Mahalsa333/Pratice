"""
Problem: Remove Duplicates from Sorted Array (Easy)

Given an integer array `nums` sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. The relative order of the elements should be kept the same.

Return `k`, the number of unique elements in `nums`. The first `k` elements of `nums` should hold the final result.

Example:
Input: nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
Output: 5, nums = [0, 1, 2, 3, 4, _, _, _, _, _]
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
nums1 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
expected_k1 = 5
expected_nums1 = [0, 1, 2, 3, 4]
k1 = solve(nums1)
print(f"Test 1:")
print(f"Expected k: {expected_k1}, Got k: {k1}")
print(f"Expected nums: {expected_nums1}, Got nums: {nums1[:k1]}\n")

# Test Case 2
nums2 = [1, 1, 2]
expected_k2 = 2
expected_nums2 = [1, 2]
k2 = solve(nums2)
print(f"Test 2:")
print(f"Expected k: {expected_k2}, Got k: {k2}")
print(f"Expected nums: {expected_nums2}, Got nums: {nums2[:k2]}\n")
