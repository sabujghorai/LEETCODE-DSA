# 53. Maximum Subarray
"""Given an integer array nums, find the subarray with the largest sum, and return its sum.

    Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
    Output: 6
    Explanation: The subarray [4,-1,2,1] has the largest sum 6.

"""


def sub_array(nums,array):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            hash








nums = [-2,1,-3,4,-1,2,1,-5,4]
print(sub_array())