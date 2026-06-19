nums = [1,2,0,4,3]

def split(nums):
    L = len(nums)
    mid = L//2
    return[nums[:mid], nums[mid:]]

print(split(nums))