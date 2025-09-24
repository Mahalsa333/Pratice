"""
Problem: Remove Element (Easy)

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in `nums` in-place. The relative order of the elements may be changed.

Return `k`, the number of elements in `nums` which are not equal to `val`.

Example:
Input: nums = [3, 2, 2, 3], val = 3
Output: 2, nums = [2, 2, _, _]
"""

def solve(nums: list[int], val: int) -> int:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1 = [3, 2, 2, 3]
val1 = 3
expected_k1 = 2
expected_nums1_sorted = [2, 2]
k1 = solve(nums1, val1)
print(f"Test 1:")
print(f"Expected k: {expected_k1}, Got k: {k1}")
# Sort the result for consistent comparison as order doesn't matter
got_nums1_sorted = sorted(nums1[:k1])
print(f"Expected nums: {expected_nums1_sorted}, Got nums: {got_nums1_sorted}\n")

# Test Case 2
nums2 = [0, 1, 2, 2, 3, 0, 4, 2]
val2 = 2
expected_k2 = 5
k2 = solve(nums2, val2)
print(f"Test 2:")
print(f"Expected k: {expected_k2}, Got k: {k2}\n")
