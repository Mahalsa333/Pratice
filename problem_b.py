"""
Problem: Valid Palindrome (Easy)

A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward.

Given a string `s`, return `True` if it is a palindrome, or `False` otherwise.

Example:
Input: s = "A man, a plan, a canal: Panama"
Output: True
Explanation: "amanaplanacanalpanama" is a palindrome.
"""

def solve(s: str) -> bool:
    x=""
    for char in s:
        if char.isalpha():
            x+=char.lower()
    left=0
    right=len(x)-1
    while left<right:
        if x[left] != x[right]:
            return  False
        else:
            left+=1
            right-=1
    return True
    pass

# --- Test Cases ---
if __name__ == "__main__":
# Test Case 1
    s1 = "A man, a plan, a canal: Panama"
    expected1 = True
    print(f"Test 1: s='{s1}'")
    print(f"Expected: {expected1}, Got: {solve(s1)}\n")

    # Test Case 2
    s2 = "race a car"
    expected2 = False
    print(f"Test 2: s='{s2}'")
    print(f"Expected: {expected2}, Got: {solve(s2)}\n")

    # Test Case 3
    s3 = " "
    expected3 = True
    print(f"Test 3: s='{s3}'")
    print(f"Expected: {expected3}, Got: {solve(s3)}\n")
