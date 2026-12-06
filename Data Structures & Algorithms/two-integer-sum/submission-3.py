class Solution:
    def twoSum(self, nums: List[int], t: int) -> List[int]:
        hmap = {}
        for i,n in enumerate(nums):
            hmap[n]=i
        for i,n in enumerate(nums):
            if t-nums[i] in hmap and hmap[t-n] != i:
                return [i,hmap[t-n]]