
"""
PROBLEM 1: TWO SUM
LeetCode: https://leetcode.com/problems/two-sum/
Difficulty: Easy
Topic: Arrays + Hash Map

PROBLEM STATEMENT:
Given an array of integers nums and an integer target,
return the indices of two numbers that add up to target.

EXAMPLE:
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]

MY UNDERSTANDING:
I need to find two different elements whose sum equals
the target and return their indices.

APPROACH 1: BRUTE FORCE
Check every possible pair using nested loops.

WHY HASH MAP?
It allows average O(1) lookup instead of checking
every possible pair.

TIME COMPLEXITY: O(n)
SPACE COMPLEXITY: O(n)

MISTAKES I MADE:
Write your mistakes here after solving.

WHAT I LEARNED:
Write what you understood from this problem.

--------------------------------------------------
MY PYTHON SOLUTION
-------------------------------------------------- """


def two_sum(target,nums):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)): # To avoid the repetation adding
            if nums[i]+nums[j] == target:
                print(nums[i],nums[j]) # If we print only i and j then it will print only the indices
    return None

nums = [1,3,2,4,5,12,6,7,8,11,14]
print(two_sum(15,nums))
