"""
Problem: Merge Sorted Array (Medium)

You are given two integer arrays `nums1` and `nums2`, sorted in non-decreasing order, and two integers `m` and `n`, representing the number of elements in `nums1` and `nums2` respectively.

Merge `nums1` and `nums2` into a single array sorted in non-decreasing order. The final sorted array should be stored inside the array `nums1`.

Example:
Input: nums1 = [1, 2, 3, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3
Output: [1, 2, 2, 3, 5, 6]
"""

def solve(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
"""
Implement your solution here.
"""
# Your code here
pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
nums1_1 = [1, 2, 3, 0, 0, 0]
m1 = 3
nums2_1 = [2, 5, 6]
n1 = 3
expected1 = [1, 2, 2, 3, 5, 6]
print(f"Test 1: nums1={nums1_1}, m={m1}, nums2={nums2_1}, n={n1}")
solve(nums1_1, m1, nums2_1, n1) # Modify in-place
print(f"Expected: {expected1}, Got: {nums1_1}\n")

# Test Case 2
nums1_2 = [0]
m2 = 0
nums2_2 = [1]
n2 = 1
expected2 = [1]
print(f"Test 2: nums1={nums1_2}, m={m2}, nums2={nums2_2}, n={n2}")
solve(nums1_2, m2, nums2_2, n2) # Modify in-place
print(f"Expected: {expected2}, Got: {nums1_2}\n")
