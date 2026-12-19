"""
Given an integer array nums, 
return all the triplets [nums[i], nums[j], nums[k]] 
such that i != j, i != k, and j != k, 
and nums[i] + nums[j] + nums[k] == 0.
"""


def three_sum(target,nums):
    answer = []
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            for k in range(j+1,len(nums)):
                if nums[i]+nums[j]+nums[k] == target:
                    triplet = sorted([nums[i],nums[j],nums[k]])
                    print(triplet)

                if triplet not in answer:
                    answer.append(triplet)

    return None

nums = [-1,0,1,2,-1,-4]
print(three_sum(0,nums))