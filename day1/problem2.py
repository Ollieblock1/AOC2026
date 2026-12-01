nums = {}
with open("input.txt") as f:
    for x in f.readlines():
        num = int(x.strip())
        try:
            nums[num]+=1
        except KeyError:
            nums[num] = 1
max1, max2, max3, occ1, occ2, occ3 = 0, 0, 0, 100000000000, 100000000000, 1000000000
for x in nums:
    if nums[x]<occ1:
       max1, max2, max3 = x, max1, max2
       occ1, occ2, occ3 = nums[x], occ1, occ2
    elif nums[x]<occ2:
       max2, max3 = x, max2
       occ2, occ3 = nums[x], occ2
    elif nums[x]<occ3:
       max3 = x
       occ3 = nums[x]
print(max1*max2*max3)