"""
Problem: Two Sum II - Input Array Is Sorted (Easy)

Given a 1-indexed array of integers `numbers` that is already sorted in non-decreasing order, find two numbers such that they add up to a specific `target` number.

Return the indices of the two numbers, `[index1, index2]`, as a 1-indexed array.

Example:
Input: numbers = [2, 7, 11, 15], target = 9
Output: [1, 2]
Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2.
"""
import numbers


def solve(numbers: list[int], target: int) -> list[int]:
    left=0
    right=len(numbers)-1
    while left<right:
        current_sum=numbers[left]+numbers[right]
        if current_sum==target:
            return [left+1, right+1]


        elif current_sum<target:
             left+=1
        else:
            right-=1
    return []
pass

# --- Test Cases ---
if __name__ == "__main__":

    # Test Case 1
    nums1 = [2, 7, 11, 15]
    target1 = 9
    expected1 = [1, 2]
    print(f"Test 1: nums={nums1}, target={target1}")
    print(f"Expected: {expected1}, Got: {solve(nums1, target1)}\n")

# Test Case 2
nums2 = [2, 3, 4]
target2 = 6
expected2 = [1, 3]
print(f"Test 2: nums={nums2}, target={target2}")
print(f"Expected: {expected2}, Got: {solve(nums2, target2)}\n")

# Test Case 3
nums3 = [-1, 0]
target3 = -1
expected3 = [1, 2]
print(f"Test 3: nums={nums3}, target={target3}")
print(f"Expected: {expected3}, Got: {solve(nums3, target3)}\n")
