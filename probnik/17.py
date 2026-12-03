nums = [int(i) for i in open('17.txt')]
m = min(i for i in nums if i > 0 and i % 35 == 0)
counter = 0
s = 0
for i in range(len(nums) - 1):
    if nums[i] != nums[i + 1] and abs(nums[i] - nums[i-1]) % m == 0:
        counter += 1
        s = max(s, nums[i] + nums[i + 1])
print(counter, s)