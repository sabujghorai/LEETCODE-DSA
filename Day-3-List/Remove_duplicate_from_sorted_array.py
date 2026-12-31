def Remove_duplicate(nums):

    if len(nums) == 0:
        return 0

    i = 0
    for j in range(1, len(nums)):
        if nums[i] != nums[j]:
            i += 1
            nums[i] = nums[j]
    return i + 1


nums = [1,1,2,2,3,3,4]
k = Remove_duplicate(nums)

print("Unique elements:", nums[:k])
print("Total unique elements:", k)