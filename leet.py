# Two Sum
# Given an array of integers nums and an integer target, return the indices of the two numbers that add up to target.
# You may assume each input has exactly one solution, and you may not use the same element twice.
# Example:
# Input: nums = [2, 7, 11, 15], target = 9
# Output: [0, 1]
# Explanation: nums[0] + nums[1] = 2 + 7 = 9

def two_sum(nums, target):
    for i, num in enumerate(nums): 
        for x, num2 in enumerate(nums):
            if i == x:
                continue
            if num + num2 == target:
                return [i, x]

def opt_two_sum(nums, target):
    seen = {}
    for x, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], x]
        seen[num] = x


# test case
nums = [2, 7, 11, 15]
target = 9
print(f'Normal: {two_sum(nums, target)}')  # expected: [0, 1]
print(f'Optimized: {opt_two_sum(nums, target)}')