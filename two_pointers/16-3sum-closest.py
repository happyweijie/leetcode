class Solution:
    """
    Two Pointers Approach

    Time: O(n^2)
    Space: O(1)
    """
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        n = len(nums)
        res = float("inf")

        for i in range(n):
            closest2Sum = self.twoSumSortedClosest(
                nums, target - nums[i], i + 1, n - 1)
            closest3Sum = nums[i] + closest2Sum

            if abs(closest3Sum - target) < abs(res - target):
                res = closest3Sum
                if res == target:
                    break

        return res

    def twoSumSortedClosest(self, nums: list[int], target: int, l: int, r: int) -> int:
        res = float("inf")

        while l < r:
            cur_sum = nums[l] + nums[r]
            if abs(cur_sum - target) < abs(res - target):
                res = cur_sum
                if res == target:
                    break

            if cur_sum > target:
                r -= 1
            else: # cur_sum < target
                l += 1

        return res
