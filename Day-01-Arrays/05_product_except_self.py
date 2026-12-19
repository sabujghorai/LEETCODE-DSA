nums = [1,2,3,4]
answer = []
for i in range(len(nums)):
    product = 1

    for j in range(len(nums)):
        if i == j:
            continue

        product *= nums[j]

    answer.append(product)

print(answer)