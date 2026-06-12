"""
Day 2/90 #90DaysOfCode
Topic: Arrays + Two Pointers Pattern
"""

# Problem 1: Leetcode 26 - Remove Duplicates from Sorted Array
def removeDuplicates(nums):
    if not nums:
        return 0

    i = 0 # slow pointer
    for j in range(1, len(nums)): # fast pointer
        if nums[j]!= nums[i]:
            i += 1
            nums[i] = nums[j]
    return i + 1

# Problem 2: Leetcode 167 - Two Sum II - Input Array Is Sorted
def twoSum(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return [left + 1, right + 1] # 1-based index
        elif current_sum < target:
            left += 1
        else:
            right -= 1

# Test Cases
if __name__ == "__main__":
    # Test Problem 1
    nums1 = [1, 1, 2]
    k = removeDuplicates(nums1)
    print(f"Remove Duplicates: {k}, nums = {nums1[:k]}") # Output: 2, nums = [1, 2]

    nums2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k2 = removeDuplicates(nums2)
    print(f"Remove Duplicates: {k2}, nums = {nums2[:k2]}") # Output: 5, nums = [0, 1, 2, 3, 4]

    # Test Problem 2
    print(f"Two Sum II: {twoSum([2, 7, 11, 15], 9)}") # Output: [1, 2]
    print(f"Two Sum II: {twoSum([2, 3, 4], 6)}") # Output: [1, 3]
    print(f"Two Sum II: {twoSum([-1, 0], -1)}") # Output: [1, 2]
