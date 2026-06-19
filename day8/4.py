def BubbleSort(nums):
    L=len(nums)
    for i in range(L-1):
        swapped=False
        if nums[i]<nums[i+1]:
            nums[i], nums[i+1] = nums[i+1],nums[i]
            swapped=True
            print(nums)
    return nums
nums = [5,4,3,1,2]
print(BubbleSort(nums))
