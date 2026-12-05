class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n):
            if i != 0 and nums[i] == nums[i - 1]:
                continue
                
            l, r = i + 1, n - 1
            target = 0 - nums[i]

            while l < r:
                if nums[l] + nums[r] < target:
                    l += 1
                elif nums[l] + nums[r] > target:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])

                    cur_l, cur_r = l, r
                    while l < n and nums[l] == nums[cur_l]:
                        l += 1

                    while r >= 0 and nums[r] == nums[cur_r]:
                        r -= 1   
        
        return res
